import { onRender, onLeave } from 'postdoc/page';
const $ = selector => document.querySelector(selector);
let motionCleanup;
onLeave(() => motionCleanup?.(), {forPage: () => true});
onRender(() => {
if (!$('#echo-state')) return;
let frequency = 38;
let day = '2026-04-13';
function updateEchograms() {
  const date = Number(day.slice(-2));
  document.querySelectorAll('[data-frequency]').forEach(button => button.setAttribute('aria-pressed', String(Number(button.dataset.frequency) === frequency)));
  document.querySelectorAll('[data-day]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.day === day)));
  for (const stage of ['raw', 'mvbs']) {
    const path = `assets/echograms/${day}-${frequency}-${stage}.png`;
    $(`#${stage}-echo`).src = path;
    $(`#${stage}-echo`).alt = `${frequency} kHz ${stage === 'raw' ? 'Sv before denoising' : 'MVBS after denoising, seabed masking and averaging'} on ${date} April 2026, with time and depth axes.`;
    $(`#${stage}-link`).href = path;
  }
  $('#echo-state').textContent = `${frequency} kHz · ${date} April 2026`;
  const band = "The band in the top 12 metres is there day and night, and we don't know what it is.";
  const notes = {
    '2026-04-13': {
      38: `Figure B at 38 kHz: specks until about 03:30, next to nothing through the day, specks again from 19:00. Times are UTC, two hours behind Trondheim. ${band}`,
      200: "At 200 kHz the slanted streaks and the stripes from top to bottom are interference. We haven't found its source.",
    },
    '2026-04-10': {
      38: `From 12:10 to 15:38 UTC the echosounder pinged every 0.17 seconds. The band at 15–35 metres in those hours is most likely the seabed's echo of an earlier ping, a false bottom. ${band}`,
      200: "At 200 kHz only 7% of the averaged cells below 30 metres hold any data, over the whole deployment. The rest was taken out as noise.",
    },
  };
  $('#echo-note').textContent = notes[day][frequency];
}
document.querySelectorAll('[data-frequency]').forEach(button => button.addEventListener('click', () => { frequency = Number(button.dataset.frequency); updateEchograms(); }));
document.querySelectorAll('[data-day]').forEach(button => button.addEventListener('click', () => { day = button.dataset.day; updateEchograms(); }));

const captions = {
  IMG_8352: 'On the water in Trondheim.',
  IMG_8360: 'The SINTEF OceanLab Munkholmen buoy in Trondheim Fjord.',
  IMG_8365: 'Taking the transducer in through the door of the buoy.',
  IMG_8370: "Ralph from SINTEF lowering the transducer through the buoy's moonpool.",
  IMG_8377: 'At the instrument cabinet.',
  IMG_8382: 'Inside the instrument cabinet.',
};
document.querySelectorAll('[data-photo]').forEach(button => button.addEventListener('click', () => {
  const name = button.dataset.photo;
  $('#large-photo').src = `assets/photos/${name}.jpg`;
  $('#large-photo').alt = captions[name];
  $('#photo-caption').textContent = `${captions[name]} Photo supplied by OceanStream.`;
  $('#photo-dialog').showModal();
}));
$('#close-photo').addEventListener('click', () => $('#photo-dialog').close());
$('#photo-dialog').addEventListener('click', event => { if (event.target === $('#photo-dialog')) $('#photo-dialog').close(); });

const diagram = $('.instrument-diagram');
const preference = matchMedia('(prefers-reduced-motion: reduce)');
let inView = false;
function updateMotion() {
  diagram.dataset.motion = inView && !preference.matches ? 'running' : 'paused';
}
const observer = new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; updateMotion(); });
observer.observe(diagram);
preference.addEventListener('change', updateMotion);
motionCleanup = () => { observer.disconnect(); preference.removeEventListener('change', updateMotion); };
updateMotion();
}, {forPage: () => true});
