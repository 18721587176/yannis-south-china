from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


PAGES = [
    ("about.html", "About Me"),
    ("destinations.html", "Destinations"),
    ("stories.html", "Client Stories"),
    ("videos.html", "Videos"),
    ("policy.html", "Entry Policy"),
    ("contact.html", "Plan My Trip"),
]


def nav_items(current: str) -> str:
    items = []
    for href, label in PAGES:
        current_attr = ' aria-current="page"' if href == current else ""
        items.append(f'<a href="{href}"{current_attr}>{label}</a>')
    return "\n      ".join(items)


def page_shell(title: str, description: str, body: str, page: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#14181a">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="images/shenzhen-hero.jpg">
  <title>{title}</title>
  <link rel="stylesheet" href="assets/css/styles.css">
  <script src="assets/js/site.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <a class="brand" href="index.html" aria-label="Yannis Chen, home">
      <b>Yannis Chen</b>
      <span>Licensed English Guide · South China</span>
    </a>
    <button class="nav-toggle" type="button" aria-label="Open navigation" aria-controls="site-nav" aria-expanded="false">
      <span aria-hidden="true"></span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Primary navigation">
      {nav_items(page)}
      <a class="nav-cta" href="contact.html">Plan My Trip</a>
    </nav>
  </header>

  <main id="main">
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          <b>Yannis Chen</b>
          <p>Licensed National Tour Guide, No. GD-EN-08217. Personal, English-language journeys through Shenzhen, Guangzhou, Gulongxia and Foshan.</p>
        </div>
        <div class="footer-col">
          <b>Explore</b>
          <a href="about.html">About Me</a>
          <a href="destinations.html">Destinations</a>
          <a href="stories.html">Client Stories</a>
          <a href="videos.html">Videos</a>
          <a href="policy.html">Entry Policy</a>
        </div>
        <div class="footer-col">
          <b>Four Places</b>
          <a href="shenzhen.html">Shenzhen</a>
          <a href="guangzhou.html">Guangzhou</a>
          <a href="gulongxia.html">Gulongxia</a>
          <a href="foshan.html">Foshan</a>
        </div>
        <div class="footer-col">
          <b>Contact</b>
          <a href="contact.html">WhatsApp +86 188 1945 2014</a>
          <a href="mailto:kris52014@sina.com">kris52014@sina.com</a>
          <a href="https://www.instagram.com/yannisinshenzhen" target="_blank" rel="noopener">@yannisinshenzhen</a>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© <span data-current-year>2026</span> Yannis Chen</span>
        <span class="footer-credit">Selected destination photos via <a href="photo-credits.html">Wikimedia Commons contributors</a>. Traveler photos supplied for the Yannis Chen trip archive.</span>
        <div class="footer-social">
          <a href="https://www.instagram.com/yannisinshenzhen" target="_blank" rel="noopener" aria-label="Instagram">IG</a>
          <a href="contact.html" aria-label="WhatsApp">WA</a>
        </div>
      </div>
    </div>
  </footer>
  <button class="back-to-top" type="button" aria-label="Back to top">↑</button>
</body>
</html>
"""


home_body = """
    <section class="home-hero" data-hero-slider aria-label="South China destinations">
      <div class="hero-slides" aria-hidden="true">
        <div class="hero-slide is-active" data-name="Shenzhen" data-chinese="深圳" style="background-image:url('images/shenzhen-hero.jpg')"></div>
        <div class="hero-slide" data-name="Guangzhou" data-chinese="广州" style="background-image:url('images/guangzhou-river-panorama.jpg'); background-position:center 55%;"></div>
        <div class="hero-slide" data-name="Gulongxia" data-chinese="古龙峡" style="background-image:url('images/gulongxia-lantern.jpg'); background-position:center 58%;"></div>
        <div class="hero-slide" data-name="Foshan" data-chinese="佛山" style="background-image:url('images/foshan-lion-dance.jpg'); background-position:center 34%;"></div>
      </div>
      <div class="hero-shade" aria-hidden="true"></div>
      <div class="hero-content">
        <div class="hero-kicker">Guangdong, through local eyes</div>
        <h1 class="hero-title">South China,<br><em>personally.</em></h1>
        <p class="hero-sub">Four places, one thoughtful guide. From Cantonese kitchens and old streets to futuristic skylines and a green canyon.</p>
        <div class="hero-actions">
          <a class="btn btn--gold" href="destinations.html">Explore the four places</a>
          <a class="btn btn--outline-light" href="about.html">Meet Yannis</a>
        </div>
      </div>
      <div class="hero-caption">
        <div class="hero-location">
          <span class="hero-location-num" data-hero-number>01</span>
          <span class="hero-location-name"><span data-hero-name>Shenzhen</span><small data-hero-chinese>深圳</small></span>
        </div>
        <div class="hero-dots" aria-label="Choose hero image">
          <button class="is-active" type="button" aria-label="Shenzhen" aria-current="true"></button>
          <button type="button" aria-label="Guangzhou" aria-current="false"></button>
          <button type="button" aria-label="Gulongxia" aria-current="false"></button>
          <button type="button" aria-label="Foshan" aria-current="false"></button>
        </div>
      </div>
    </section>

    <section class="section intro-band">
      <div class="wrap">
        <div class="intro-grid reveal">
          <div>
            <span class="section-label">A closer way to travel</span>
            <h2 class="intro-title">Not a list of landmarks.<br>An <em>entrance</em> into local life.</h2>
          </div>
          <div class="intro-aside">
            <p>I help international travelers move through South China with confidence: language, transport, food, etiquette and the small details that turn a sightseeing day into a real connection.</p>
            <a class="text-link" href="about.html">Why travel with me</a>
          </div>
        </div>
        <div class="stats reveal">
          <div class="stat"><strong>8+</strong><span>Years guiding</span></div>
          <div class="stat"><strong>300+</strong><span>Tours completed</span></div>
          <div class="stat"><strong>40+</strong><span>Nationalities hosted</span></div>
          <div class="stat"><strong>04</strong><span>Curated destinations</span></div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="section-head reveal">
          <div>
            <span class="section-label">The Collection</span>
            <h2 class="section-title">Four ways to meet Guangdong</h2>
          </div>
          <p class="section-copy">A deliberately short collection. Each place has a distinct rhythm, and each itinerary can be shaped around your pace, interests and appetite.</p>
        </div>
        <div class="journey-grid">
          <a class="journey-card reveal" href="shenzhen.html">
            <div class="journey-bg" style="background-image:url('images/shenzhen-skyline.jpg')"></div>
            <span class="journey-num">01</span>
            <div class="journey-body"><span class="journey-meta">Innovation · Coast · Night views</span><h3>Shenzhen <small>深圳</small></h3><p>A young megacity where tech, design and the South China Sea meet.</p></div>
            <span class="journey-enter">View route</span>
          </a>
          <a class="journey-card reveal" href="guangzhou.html">
            <div class="journey-bg" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div>
            <span class="journey-num">02</span>
            <div class="journey-body"><span class="journey-meta">Cantonese culture · Food · River</span><h3>Guangzhou <small>广州</small></h3><p>Old Canton, dim sum mornings and a luminous modern skyline.</p></div>
            <span class="journey-enter">View route</span>
          </a>
          <a class="journey-card reveal" href="gulongxia.html">
            <div class="journey-bg" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 48%;"></div>
            <span class="journey-num">03</span>
            <div class="journey-body"><span class="journey-meta">Waterfalls · Glass bridge · Adventure</span><h3>Gulongxia <small>古龙峡</small></h3><p>A dramatic green escape in Qingyuan, made for a day outside the city.</p></div>
            <span class="journey-enter">View route</span>
          </a>
          <a class="journey-card reveal" href="foshan.html">
            <div class="journey-bg" style="background-image:url('images/foshan-temple.jpg')"></div>
            <span class="journey-num">04</span>
            <div class="journey-body"><span class="journey-meta">Kung fu · Lion dance · Craft</span><h3>Foshan <small>佛山</small></h3><p>The living home of Lingnan culture, martial arts and ceramic craft.</p></div>
            <span class="journey-enter">View route</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="editorial-split reveal">
          <div class="editorial-media" style="background-image:url('images/yannis-portrait.jpg')"></div>
          <div class="editorial-copy">
            <span class="section-label">Your guide</span>
            <h2 class="section-title">Eight years of turning unfamiliar places into easy days.</h2>
            <p>My work is not to move you quickly from one photo stop to the next. It is to read the city with you — the stories under the surface, the right table, the quiet timing, the detail you would otherwise miss.</p>
            <ul class="feature-list">
              <li><span class="feature-mark" aria-hidden="true"></span><span><b>Licensed English-speaking guide</b><span>Guangdong Provincial Department of Culture and Tourism · No. GD-EN-08217</span></span></li>
              <li><span class="feature-mark" aria-hidden="true"></span><span><b>Clear planning before arrival</b><span>Entry questions, routes, transport, dietary needs and realistic timing</span></span></li>
              <li><span class="feature-mark" aria-hidden="true"></span><span><b>Flexible on the day</b><span>Room for one more coffee, an unplanned market, or a slower afternoon</span></span></li>
            </ul>
            <a class="text-link" href="about.html">About Yannis</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Yannis & Her Travelers</span><h2 class="section-title">The part after the photographs.</h2></div>
          <p class="section-copy">The best travel memories are often small: a meal shared, a conversation understood, a place that suddenly feels familiar. Step inside a growing archive of real people and real days on tour.</p>
        </div>
        <div class="story-showcase reveal">
          <div class="story-photo" style="background-image:url('images/stories/story-collage.jpg'); background-position:center;">
            <div class="story-photo-label"><span>Story archive</span><b>People, places, moments</b></div>
          </div>
          <div class="story-quote">
            <span class="story-quote-mark">“</span>
            <blockquote>The most memorable day is not always the fullest one. It is the one that starts to feel like yours.</blockquote>
            <cite>Yannis Chen · Guiding philosophy</cite>
            <a class="text-link" href="stories.html">Visit the story archive</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">A Simple Start</span><h2 class="section-title">From first message to first day</h2></div>
          <a class="text-link" href="contact.html">Start planning</a>
        </div>
        <div class="plan-strip reveal">
          <div class="plan-step"><span>01</span><h3>Tell me the essentials</h3><p>Travel dates, group size, interests and the places already on your list.</p></div>
          <div class="plan-step"><span>02</span><h3>We shape the route</h3><p>A short conversation about pace, food, practical needs and what matters most.</p></div>
          <div class="plan-step"><span>03</span><h3>You receive a clear plan</h3><p>A tailored route, timing and quote with the details that matter before booking.</p></div>
          <div class="plan-step"><span>04</span><h3>Arrive and settle in</h3><p>Meet locally, move with confidence and leave room for the unexpected.</p></div>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Ready when you are</span>
        <h2>Build a South China trip around your pace, not a checklist.</h2>
        <div class="cta-actions">
          <a class="btn btn--gold" href="contact.html">Plan my trip</a>
          <a class="btn btn--outline-light" href="stories.html">Read traveler stories</a>
        </div>
      </div>
    </section>
"""


about_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/yannis-portrait.jpg'); background-position:center 30%;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>About Me</span></div>
        <h1 class="page-title">About Yannis</h1>
        <p class="page-subtitle">A licensed English-speaking guide based in Guangdong, helping international travelers feel at home in South China.</p>
        <div class="page-hero__footer"><span>Guiding since 2018</span><span>Guangdong · China</span><span>English · Mandarin</span></div>
      </div>
    </section>

    <section class="section section--compact">
      <div class="wrap">
        <div class="about-split reveal">
          <div class="about-portrait" style="background-image:url('images/yannis-portrait.jpg')"></div>
          <div class="about-copy">
            <span class="section-label">Why travel with me</span>
            <blockquote>“A good guide opens doors. A great guide helps you feel at home on the other side.”</blockquote>
            <p>I am Yannis, a licensed English-speaking guide who has spent eight years introducing travelers from more than 40 countries to China. I started with ambitious multi-city itineraries. Over time, I learned that travelers often remember the smaller details most: the right dim sum order, a conversation in a family shop, a local train, a street after the crowds had gone.</p>
            <p>This South China collection is intentionally compact. Shenzhen, Guangzhou, Gulongxia and Foshan each offer a different view of the region, and I know them closely enough to adapt the day around you rather than forcing you into a fixed schedule.</p>
            <a class="text-link" href="contact.html">Tell me about your trip</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section--compact">
      <div class="wrap">
        <div class="stats reveal">
          <div class="stat"><strong>8+</strong><span>Years guiding</span></div>
          <div class="stat"><strong>300+</strong><span>Tours completed</span></div>
          <div class="stat"><strong>40+</strong><span>Nationalities hosted</span></div>
          <div class="stat"><strong>04</strong><span>Curated destinations</span></div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Credentials</span><h2 class="section-title">Licensed, experienced, and easy to reach.</h2></div>
          <p class="section-copy">The practical details behind a calm, well-prepared travel day.</p>
        </div>
        <div class="credential-grid reveal">
          <div class="credential"><span>01</span><h3>Licensed National Tour Guide</h3><p>Certificate No. GD-EN-08217, issued by the Guangdong Provincial Department of Culture and Tourism.</p></div>
          <div class="credential"><span>02</span><h3>Fluent English & Mandarin</h3><p>TEM-8 English certification and Cambridge Business English Higher, with years of daily cross-cultural guiding.</p></div>
          <div class="credential"><span>03</span><h3>First aid & group leadership</h3><p>Red Cross basic first-aid certification, with practical support for families, couples and small private groups.</p></div>
          <div class="credential"><span>04</span><h3>300+ tours, 40+ nationalities</h3><p>Experience across Europe, the Americas, Asia and Oceania, including first-time visitors and seasoned China travelers.</p></div>
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">How I Guide</span><h2 class="section-title">Prepared in the details. Open to the moment.</h2></div>
          <p class="section-copy">A private trip should feel structured without feeling scripted. These three principles guide every itinerary.</p>
        </div>
        <div class="values-row reveal">
          <article class="value-card"><span>01</span><h3>Read the person</h3><p>Some travelers want every story. Others want a long lunch and fewer stops. I listen first, then adjust the rhythm.</p></article>
          <article class="value-card"><span>02</span><h3>Remove the friction</h3><p>Language, tickets, transport, ordering, payments and timing are handled clearly so the day feels lighter.</p></article>
          <article class="value-card"><span>03</span><h3>Make a real connection</h3><p>I want you to leave with more than pictures: a sense of how people here live, eat, work and celebrate.</p></article>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Let’s begin with a conversation</span>
        <h2>Tell me what would make this trip feel memorable to you.</h2>
        <a class="btn btn--gold" href="contact.html">Plan my trip</a>
      </div>
    </section>
"""


destinations_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/shenzhen-hero.jpg');"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Destinations</span></div>
        <h1 class="page-title">Four places,<br>four different rhythms.</h1>
        <p class="page-subtitle">A focused South China collection: city energy, Cantonese culture, a green canyon and the home of Lingnan craft.</p>
        <div class="page-hero__footer"><span>Curated by Yannis</span><span>Private routes from 1 to 3 days</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">The Collection</span><h2 class="section-title">Choose your way in</h2></div>
          <p class="section-copy">Open any place for route ideas, essential stops and practical notes. Each itinerary is a starting point, not a fixed group schedule.</p>
        </div>
        <div class="destination-hero-grid">
          <a class="destination-feature reveal" href="shenzhen.html">
            <div class="destination-feature__bg" style="background-image:url('images/shenzhen-skyline.jpg')"></div>
            <div class="destination-feature__content">
              <span class="destination-feature__meta">01 · Innovation by the sea</span>
              <h2>Shenzhen <small>深圳</small></h2>
              <p>Robotaxis, design districts, museums and an easy coastal escape — China’s youngest megacity in one clear route.</p>
              <span class="destination-feature__link">Explore Shenzhen</span>
            </div>
          </a>
          <a class="destination-feature reveal" href="guangzhou.html">
            <div class="destination-feature__bg" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div>
            <div class="destination-feature__content">
              <span class="destination-feature__meta">02 · Old Canton, new skyline</span>
              <h2>Guangzhou <small>广州</small></h2>
              <p>Morning tea, ancestral halls, historic arcades and a river lit by the Canton Tower after dark.</p>
              <span class="destination-feature__link">Explore Guangzhou</span>
            </div>
          </a>
          <a class="destination-feature reveal" href="gulongxia.html">
            <div class="destination-feature__bg" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 46%;"></div>
            <div class="destination-feature__content">
              <span class="destination-feature__meta">03 · Water, stone and forest</span>
              <h2>Gulongxia <small>古龙峡</small></h2>
              <p>A canyon day in Qingyuan with waterfall views, a high glass bridge and a refreshing change of scenery.</p>
              <span class="destination-feature__link">Explore Gulongxia</span>
            </div>
          </a>
          <a class="destination-feature reveal" href="foshan.html">
            <div class="destination-feature__bg" style="background-image:url('images/foshan-destination.jpg')"></div>
            <div class="destination-feature__content">
              <span class="destination-feature__meta">04 · Kung fu and living craft</span>
              <h2>Foshan <small>佛山</small></h2>
              <p>Lion dance at the Ancestral Temple, martial-arts heritage, ceramics and the food traditions of Shunde.</p>
              <span class="destination-feature__link">Explore Foshan</span>
            </div>
          </a>
        </div>
        <div class="destination-at-a-glance reveal">
          <div class="glance"><b>Shenzhen</b><span>Best for technology, skyline views, modern design and coastal walks.</span></div>
          <div class="glance"><b>Guangzhou</b><span>Best for Cantonese food, history, architecture and river nights.</span></div>
          <div class="glance"><b>Gulongxia</b><span>Best for waterfalls, glass-bridge views, nature and light adventure.</span></div>
          <div class="glance"><b>Foshan</b><span>Best for kung fu, lion dance, ceramics and Lingnan craft.</span></div>
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Suggested Combinations</span><h2 class="section-title">Short trips that still feel complete.</h2></div>
          <p class="section-copy">Because Shenzhen, Guangzhou, Gulongxia and Foshan sit close together, you can mix city and nature without losing a day to long-distance travel.</p>
        </div>
        <div class="values-row reveal">
          <article class="value-card"><span>2 DAYS</span><h3>Guangzhou + Foshan</h3><p>Dim sum and old Canton on day one; Ancestral Temple, lion dance and Lingnan neighborhoods on day two.</p></article>
          <article class="value-card"><span>2 DAYS</span><h3>Shenzhen + Gulongxia</h3><p>Modern city energy and a skyline evening, followed by a full canyon and waterfall day in Qingyuan.</p></article>
          <article class="value-card"><span>3–4 DAYS</span><h3>The South China Set</h3><p>A balanced private route through all four places, with enough time to eat well and slow down.</p></article>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Make it yours</span>
        <h2>Not sure how many days you need, or where to begin?</h2>
        <a class="btn btn--gold" href="contact.html">Ask Yannis</a>
      </div>
    </section>
"""


shenzhen_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/shenzhen-hero.jpg');"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="destinations.html">Destinations</a><span>/</span><span>Shenzhen</span></div>
        <h1 class="page-title">Shenzhen <small>深圳</small></h1>
        <p class="page-subtitle">China’s youngest megacity — where ambitious technology meets a relaxed subtropical coastline.</p>
        <div class="page-hero__footer"><span>01 · Innovation by the sea</span><span>1–3 day routes</span><span>Private guiding</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="detail-intro reveal">
          <div>
            <span class="section-label">Route Introduction</span>
            <h2 class="detail-intro__title">A city built to look forward — with a story worth slowing down for.</h2>
          </div>
          <div class="detail-intro__copy">
            <p>Shenzhen is often described through speed: four decades from fishing towns and border fields to one of Asia’s most influential cities. On the ground, that story is more human — families who watched the skyline rise, designers testing new ideas, and neighborhoods that still carry traces of the old coastline.</p>
            <p>These routes connect the future-facing city with its museums, parks and easy access to the South China Sea. They work well as a Hong Kong add-on, a business-trip extension, or a first introduction to modern China.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="route-section">
          <div class="route-section__title reveal">
            <span class="section-label">Tour Packages</span>
            <h2>Explore Shenzhen like a local</h2>
            <p>Three flexible starting points. We can shorten, combine or redesign any of them around your interests.</p>
          </div>
          <div class="package-list">
            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">1 Day</span><h3>Future Shenzhen</h3><p>A compact look at the technology and design shaping everyday city life.</p></div>
                <span class="package-number">01</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-robotaxi.jpg')"></div><div><h4>Autonomous driving experience</h4><p>Ride through the city in a self-driving robotaxi and learn how Shenzhen tests new mobility.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-robot.jpg')"></div><div><h4>Robotics and design</h4><p>Meet service robots and see how hardware, software and rapid prototyping connect.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-talent-park.jpg')"></div><div><h4>Talent Park</h4><p>An easy waterfront walk with strong views of the Shenzhen Bay skyline.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-light-show.jpg')"></div><div><h4>Evening light and skyline</h4><p>Finish with a skyline-focused evening; show schedules and access can vary.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">2 Days</span><h3>History Meets Innovation</h3><p>The clearest short route for understanding how Shenzhen became Shenzhen.</p></div>
                <span class="package-number">02</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · The city’s story</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-museum.jpg')"></div><div><h4>Shenzhen Museum</h4><p>Follow the city’s transformation through regional history, reform-era exhibits and everyday objects.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-lianhua-park.jpg')"></div><div><h4>Lianhua Mountain Park</h4><p>A short climb to a broad view across the Civic Center and Futian district.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-skyline.jpg')"></div><div><h4>Futian after dark</h4><p>See the financial district shift from workday momentum to illuminated skyline.</p></div></div>
                <div class="route-day">Day 2 · The city’s ideas</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-drone.jpg')"></div><div><h4>Drone delivery and smart-city systems</h4><p>A practical look at the logistics and infrastructure behind the futuristic headlines.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-robot.jpg')"></div><div><h4>Robotics experience</h4><p>Time with robots designed for daily life, entertainment and public services.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-talent-park.jpg')"></div><div><h4>Waterfront evening</h4><p>A relaxed close to the day with bay views and the option of a local dinner.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">3 Days</span><h3>Coast, History & Technology</h3><p>A balanced route for travelers who want the sea as well as the skyline.</p></div>
                <span class="package-number">03</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · Peninsula and coast</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-observatory.jpg')"></div><div><h4>Dapeng coast</h4><p>Clear water, low-rise villages and a slower edge of the city.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-luzui.jpg')"></div><div><h4>Lu Zui</h4><p>A coastal stop for sea air, photography and an easy meal by the water.</p></div></div>
                <div class="route-day">Day 2 · A city in motion</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-museum.jpg')"></div><div><h4>Museum and Civic Center</h4><p>Context first, then a walk through the district that represents modern Shenzhen.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-lianhua-park.jpg')"></div><div><h4>Lianhua Mountain sunset</h4><p>A comfortable hill walk with the city laid out below.</p></div></div>
                <div class="route-day">Day 3 · Everyday innovation</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-robotaxi.jpg')"></div><div><h4>Robotaxi and technology stops</h4><p>Ride, test and ask questions about the systems changing mobility in China.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/shenzhen-talent-park.jpg')"></div><div><h4>Bay-side farewell</h4><p>A final waterfront walk with time for dinner before departure.</p></div></div>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Core Attractions</span><h2 class="section-title">What to see in Shenzhen</h2></div>
          <p class="section-copy">The essential threads I build a Shenzhen route around: the city’s story, its skyline, its technology and its coast.</p>
        </div>
        <div class="highlight-grid">
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-skyline.jpg')"></div><h3>Shenzhen Bay skyline</h3><p>A water-facing panorama that makes the scale of the city easy to understand.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-lianhua-park.jpg')"></div><h3>Lianhua Mountain Park</h3><p>A short urban climb with one of the best free views over the civic district.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-museum.jpg')"></div><h3>Shenzhen Museum</h3><p>Essential context on reform, migration, innovation and everyday life in the region.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-robot.jpg')"></div><h3>Robotics experiences</h3><p>Hands-on encounters that turn abstract technology headlines into something tangible.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-talent-park.jpg')"></div><h3>Talent Park</h3><p>A modern waterfront landscape for walking, coffee and skyline photography.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/shenzhen-luzui.jpg')"></div><h3>Dapeng coast</h3><p>A quieter side of Shenzhen where the city opens into the South China Sea.</p></article>
        </div>
        <div class="travel-note reveal"><b>i</b><p>Robotaxi access, drone demonstrations, light shows and museum opening hours can change. These experiences are subject to current availability and booking conditions; I will confirm them before finalizing your route.</p></div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Build your Shenzhen day</span>
        <h2>Tell me whether you want more skyline, more coast, or more technology.</h2>
        <a class="btn btn--gold" href="contact.html">Plan Shenzhen</a>
      </div>
    </section>
"""


guangzhou_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/guangzhou-canton-tower.jpg'); background-position:center 37%;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="destinations.html">Destinations</a><span>/</span><span>Guangzhou</span></div>
        <h1 class="page-title">Guangzhou <small>广州</small></h1>
        <p class="page-subtitle">The long memory and easy appetite of South China’s great Cantonese city.</p>
        <div class="page-hero__footer"><span>02 · Old Canton, new skyline</span><span>1–3 day routes</span><span>Food-focused walks</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="detail-intro reveal">
          <div>
            <span class="section-label">Route Introduction</span>
            <h2 class="detail-intro__title">A city best understood through its table, its arcades and its river.</h2>
          </div>
          <div class="detail-intro__copy">
            <p>Guangzhou has been a trading city for centuries, open to the sea and shaped by movement. That history shows up in the cuisine, the layered neighborhoods, the Cantonese language and a civic culture that feels both practical and sociable.</p>
            <p>Begin slowly with morning tea. From there, ancestral halls, museum collections, historic shopping streets and the Pearl River create a route that moves naturally between old Canton and the luminous modern skyline.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="route-section">
          <div class="route-section__title reveal">
            <span class="section-label">Tour Packages</span>
            <h2>Explore Guangzhou — history, food and river light</h2>
            <p>Designed for first-time visitors, food lovers, families and anyone who would rather understand a place than pass through it.</p>
          </div>
          <div class="package-list">
            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">1 Day</span><h3>Old Canton</h3><p>A compact introduction to Cantonese craft, architecture and the pleasure of a proper tea-house meal.</p></div>
                <span class="package-number">01</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Cantonese morning tea</h4><p>Learn how to order, share and pace a real dim sum breakfast with tea.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div><div><h4>Chen Clan Ancestral Hall</h4><p>Read Lingnan social history through wood carving, ceramics, rooftops and family ritual.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><div><h4>Shangxiajiu</h4><p>Arcaded streets, local snacks and the everyday commercial life of old Guangzhou.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-canton-tower.jpg')"></div><div><h4>Canton Tower at night</h4><p>A river-side finish beneath one of the city’s most recognizable modern landmarks.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">2 Days</span><h3>History & River</h3><p>A deeper route connecting the city’s oldest stories to its contemporary waterfront.</p></div>
                <span class="package-number">02</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · Layers of the city</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div><div><h4>Chen Clan Ancestral Hall</h4><p>A rich visual introduction to Lingnan craftsmanship and clan culture.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-nanyue-museum.jpg')"></div><div><h4>Nanyue King Museum</h4><p>An archaeological collection that pushes the city’s story back more than two millennia.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>A slow Cantonese lunch</h4><p>A meal built around conversation, technique and regional ingredients.</p></div></div>
                <div class="route-day">Day 2 · The living river</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><div><h4>Historic streets</h4><p>Neighborhood shops, architecture and snacks beyond the main sightseeing circuit.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-pearl-river.jpg')"></div><div><h4>Pearl River cruise</h4><p>See the city from the water as the skyline begins to glow.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-canton-tower.jpg')"></div><div><h4>Canton Tower</h4><p>Choose a tower visit or an exterior viewpoint depending on weather and timing.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">3 Days</span><h3>Culture, Food & Modern Guangzhou</h3><p>The fullest Guangzhou route, with room for neighborhoods, markets and a slower food day.</p></div>
                <span class="package-number">03</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · Classical Cantonese culture</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div><div><h4>Chen Clan Ancestral Hall</h4><p>Architecture, folk art and the social history behind the decoration.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-nanyue-museum.jpg')"></div><div><h4>Nanyue King Museum</h4><p>The region’s early history through one remarkable archaeological site.</p></div></div>
                <div class="route-day">Day 2 · Streets and flavors</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Tea house breakfast</h4><p>Start with dumplings, rice rolls, pastry, tea and the rituals around them.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><div><h4>Old neighborhood walk</h4><p>Arcades, small manufacturers, food shops and changing daily life.</p></div></div>
                <div class="route-day">Day 3 · Guangzhou today</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-pearl-river.jpg')"></div><div><h4>Pearl River and skyline</h4><p>A relaxed final day shaped around design, riverfront space and evening light.</p></div></div>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Core Experiences</span><h2 class="section-title">What to see and taste in Guangzhou</h2></div>
          <p class="section-copy">A balanced Guangzhou day needs both the historical frame and the city’s unmistakable table culture.</p>
        </div>
        <div class="highlight-grid">
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><h3>Cantonese dim sum</h3><p>Not just a meal: a morning ritual of tea, shared baskets and conversation.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-chen-hall.jpg')"></div><h3>Chen Clan Ancestral Hall</h3><p>An exceptional introduction to Lingnan architecture and decorative arts.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-nanyue-museum.jpg')"></div><h3>Nanyue King Museum</h3><p>An excavated tomb and collection that reveal early regional power and exchange.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><h3>Shangxiajiu</h3><p>Historic arcades and lively local commerce, especially rewarding with context.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-pearl-river.jpg')"></div><h3>Pearl River</h3><p>The river connects trading history, neighborhoods and the modern skyline.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-canton-tower.jpg')"></div><h3>Canton Tower</h3><p>A night-time landmark best experienced with a flexible weather plan.</p></article>
        </div>
        <div class="travel-note reveal"><b>i</b><p>Museum closures, cruise schedules and tower visibility can vary by date and weather. I will verify opening hours and suggest an indoor alternative when conditions are uncertain.</p></div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Your Guangzhou table</span>
        <h2>Tell me what you want to eat, and I’ll build the city around it.</h2>
        <a class="btn btn--gold" href="contact.html">Plan Guangzhou</a>
      </div>
    </section>
"""


gulongxia_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 46%;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="destinations.html">Destinations</a><span>/</span><span>Gulongxia</span></div>
        <h1 class="page-title">Gulongxia <small>古龙峡</small></h1>
        <p class="page-subtitle">A green canyon day in Qingyuan: falling water, forest air and a high glass bridge above it all.</p>
        <div class="page-hero__footer"><span>03 · Water, stone and forest</span><span>Day trip from Guangzhou or Shenzhen</span><span>Weather dependent</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="detail-intro reveal">
          <div>
            <span class="section-label">Route Introduction</span>
            <h2 class="detail-intro__title">The city disappears. The valley takes over.</h2>
          </div>
          <div class="detail-intro__copy">
            <p>Gulongxia sits in the hills of Qingyuan, within reach of Guangzhou and Shenzhen but far enough to feel like a proper change of scenery. The main experience is built around the canyon: waterfalls, cliff paths, elevated viewpoints and a glass bridge crossing the green valley.</p>
            <p>This is a flexible outdoor day rather than a box to tick. We can prioritize the canyon walk and photography, add the adventure activities if operating, or keep the pace gentle with more time for views and a local meal.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="route-section">
          <div class="route-section__title reveal">
            <span class="section-label">Tour Packages</span>
            <h2>Into Gulongxia</h2>
            <p>Routes are planned around season, weather, walking comfort and the current operation of paid attractions.</p>
          </div>
          <div class="package-list">
            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">1 Day</span><h3>Waterfall & Glass Bridge</h3><p>The signature first visit, focused on the landscape and the best viewpoints.</p></div>
                <span class="package-number">01</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 62%;"></div><div><h4>Canyon arrival</h4><p>Ease into the landscape with a short orientation and a route suited to your walking pace.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 68%;"></div><div><h4>Waterfall viewpoints</h4><p>Follow the valley paths and pause where the water and forest open up.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 40%;"></div><div><h4>Glass bridge</h4><p>Cross high above the canyon for the clearest sense of its scale and depth.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Qingyuan meal</h4><p>Finish with local food and time to rest before returning to the city.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">2 Days</span><h3>Gulongxia & Qingyuan</h3><p>A slower overnight route with the canyon at its center and Qingyuan in the margins.</p></div>
                <span class="package-number">02</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · Canyon day</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 48%;"></div><div><h4>Gulongxia scenic area</h4><p>Waterfall paths, bridge views and photography with time for the crowds to thin.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Qingyuan dinner</h4><p>A relaxed evening exploring the city’s own table traditions.</p></div></div>
                <div class="route-day">Day 2 · A local morning</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><div><h4>Qingyuan city walk</h4><p>Markets, riverside spaces and everyday northern Guangdong life.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-pearl-river.jpg')"></div><div><h4>Return at an easy pace</h4><p>Finish with time for lunch before the drive back to Guangzhou or Shenzhen.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">Active Day</span><h3>Nature & Adventure Focus</h3><p>For travelers who want more movement, subject to age, health and current safety rules.</p></div>
                <span class="package-number">03</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 58%;"></div><div><h4>Extended valley walk</h4><p>Spend more time on the trails and at the waterfall viewpoints.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 36%;"></div><div><h4>High viewpoints</h4><p>Use the bridge and elevated platforms for a different perspective on the canyon.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 72%;"></div><div><h4>Seasonal adventure options</h4><p>Rafting or other activities only when in operation and suitable for the group.</p></div></div>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Landscape Notes</span><h2 class="section-title">Three ways to experience the canyon</h2></div>
          <p class="section-copy">The scenic area combines natural landscape, engineered viewpoints and seasonal adventure. Conditions matter, so the final route is confirmed close to your travel date.</p>
        </div>
        <div class="highlight-grid">
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 64%;"></div><h3>Gulong waterfall group</h3><p>The layered falls and surrounding forest give the valley its dramatic sense of depth.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 38%;"></div><h3>Glass bridge and platforms</h3><p>Elevated viewpoints add scale and a clear look across the canyon, with access subject to operation.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/gulongxia-hero.jpg'); background-position:center 74%;"></div><h3>Green canyon trails</h3><p>Walking paths alternate between water, stone and forest, with plenty of natural shade.</p></article>
        </div>
        <div class="travel-note reveal"><b>i</b><p>Wear shoes with good grip and bring rain protection. Trails, glass structures and rafting may close in heavy rain, high winds or maintenance periods; children and older travelers may have separate activity restrictions.</p></div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">A day outside the city</span>
        <h2>Add a canyon, a waterfall and a deep breath to your South China trip.</h2>
        <a class="btn btn--gold" href="contact.html">Plan Gulongxia</a>
      </div>
    </section>
"""


foshan_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/foshan-temple.jpg');"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="destinations.html">Destinations</a><span>/</span><span>Foshan</span></div>
        <h1 class="page-title">Foshan <small>佛山</small></h1>
        <p class="page-subtitle">The living home of Lingnan culture, kung fu, lion dance and ceramic craft.</p>
        <div class="page-hero__footer"><span>04 · Kung fu and living craft</span><span>1–2 day routes</span><span>Easy Guangzhou add-on</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="detail-intro reveal">
          <div>
            <span class="section-label">Route Introduction</span>
            <h2 class="detail-intro__title">A city whose traditions are still practiced, not simply displayed.</h2>
          </div>
          <div class="detail-intro__copy">
            <p>Foshan is closely associated with Cantonese martial arts, the Wong Fei-hung story, lion dance and the pottery traditions of Shiwan. Its cultural core is compact enough to explore deeply, with neighborhoods, temples and workshops that remain part of everyday civic life.</p>
            <p>Foshan also offers one of the easiest cultural extensions from Guangzhou. The Ancestral Temple provides a vivid centerpiece; beyond it, craft studios, historic streets and the food traditions of Shunde reveal why this part of Guangdong has such a strong local identity.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="route-section">
          <div class="route-section__title reveal">
            <span class="section-label">Tour Packages</span>
            <h2>Explore Foshan — culture in motion</h2>
            <p>Routes balance scheduled performances with the quieter craft and neighborhood stories that make the culture tangible.</p>
          </div>
          <div class="package-list">
            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">1 Day</span><h3>Kung Fu & Ancestral Temple</h3><p>A focused cultural day built around Foshan’s best-known living traditions.</p></div>
                <span class="package-number">01</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-temple.jpg')"></div><div><h4>Foshan Ancestral Temple</h4><p>Read the architecture, local beliefs and civic history behind one of Lingnan’s great temple complexes.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-lion-dance.jpg'); background-position:center 45%;"></div><div><h4>Lion dance performance</h4><p>Watch the movement, music and symbolism when the scheduled performance is operating.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-dragon-dance.jpg'); background-position:center 38%;"></div><div><h4>Martial arts heritage</h4><p>Understand how Foshan’s schools, stories and public culture became part of Cantonese identity.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Foshan flavors</h4><p>Finish with a local meal and a walk through the surrounding historic streets.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">2 Days</span><h3>Foshan Culture & Shunde Food</h3><p>A richer route pairing the urban cultural core with Nanhai and Shunde.</p></div>
                <span class="package-number">02</span>
              </div>
              <div class="route-line">
                <div class="route-day">Day 1 · Temple, craft and performance</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-temple.jpg')"></div><div><h4>Ancestral Temple</h4><p>A morning of architecture, local ritual and the story of the city.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-lion-dance.jpg'); background-position:center 45%;"></div><div><h4>Lion dance</h4><p>See the athleticism and symbolism of a tradition tied deeply to Foshan.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><div><h4>Craft and old streets</h4><p>Ceramics, small workshops and the texture of everyday local life.</p></div></div>
                <div class="route-day">Day 2 · Nanhai or Shunde</div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-dragon-dance.jpg'); background-position:center 40%;"></div><div><h4>Cultural district</h4><p>Choose Xiqiao Mountain heritage or a slower Shunde neighborhood route.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Shunde food trail</h4><p>Explore the district’s celebrated cooking with a route designed around appetite.</p></div></div>
              </div>
            </article>

            <article class="package reveal">
              <div class="package-head">
                <div><span class="package-days">Guangzhou Add-on</span><h3>Foshan Culture Half-Day</h3><p>For travelers with limited time who want one strong, deeply local experience.</p></div>
                <span class="package-number">03</span>
              </div>
              <div class="route-line">
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-temple.jpg')"></div><div><h4>Ancestral Temple</h4><p>Focused commentary on Lingnan architecture, local religion and civic history.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/foshan-lion-dance.jpg'); background-position:center 45%;"></div><div><h4>Scheduled lion dance</h4><p>Timed around the day’s performance for the most vivid short visit.</p></div></div>
                <div class="route-stop"><div class="route-stop__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><div><h4>Foshan lunch</h4><p>A compact food stop before returning to Guangzhou.</p></div></div>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Living Culture</span><h2 class="section-title">What makes Foshan distinct</h2></div>
          <p class="section-copy">The city is not a heritage stage set. Its craft, performance and neighborhood culture remain active parts of local life.</p>
        </div>
        <div class="highlight-grid">
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/foshan-temple.jpg')"></div><h3>Foshan Ancestral Temple</h3><p>The essential cultural starting point, rich in architectural details and local history.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/foshan-lion-dance.jpg'); background-position:center 42%;"></div><h3>Lion dance</h3><p>A physical, musical tradition of good fortune, skill and community pride.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/foshan-dragon-dance.jpg'); background-position:center 35%;"></div><h3>Kung fu heritage</h3><p>Foshan’s martial-arts stories connect famous figures with real neighborhoods and schools.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-dimsum.jpg')"></div><h3>Shunde cuisine</h3><p>A regional food tradition with a precise approach to texture, freshness and technique.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/guangzhou-shangxiajiu.jpg')"></div><h3>Craft streets</h3><p>Small studios and old commercial streets provide a quieter counterpoint to the headline sights.</p></article>
          <article class="highlight-card reveal"><div class="highlight-card__photo" style="background-image:url('images/foshan-temple.jpg'); background-position:center 70%;"></div><h3>Lingnan architecture</h3><p>Roof ridges, carvings, ceramics and courtyard planning reveal a distinctive regional style.</p></article>
        </div>
        <div class="travel-note reveal"><b>i</b><p>Scheduled cultural performances can be changed or cancelled for weather, maintenance or special events. Shunde and Nanhai also require additional travel time, so I will confirm the final route after discussing your priorities.</p></div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Culture you can feel</span>
        <h2>See Foshan through its performances, workshops, flavors and neighborhoods.</h2>
        <a class="btn btn--gold" href="contact.html">Plan Foshan</a>
      </div>
    </section>
"""


stories_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/stories-cover.jpg'); background-position:center 36%;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Yannis & Her Travelers</span></div>
        <h1 class="page-title">Yannis &<br>her travelers</h1>
        <p class="page-subtitle">A living archive of the people, conversations and small moments that turned a tour into a memory.</p>
        <div class="page-hero__footer"><span>Client stories</span><span>Traveler feedback</span><span>Shared photographs</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="story-intro reveal">
          <div><span class="section-label">A Different Kind of Gallery</span><h2>The part after the itinerary.</h2></div>
          <div class="story-intro__copy">
            <p>Travel is remembered through people. These are real moments from private tours and city days — shared laughs on the glass bridge, a family lunch, a shopping stop, and the small pauses between the landmarks.</p>
            <div class="story-note"><strong>Yannis &amp; Her Travelers:</strong> A growing photo archive. New traveler stories and written reflections can be added as more journeys are documented.</div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim" aria-labelledby="stories-heading">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Traveler Archive</span><h2 class="section-title" id="stories-heading">Moments with Yannis</h2></div>
          <p class="section-copy">Eleven photographs from time spent together around South China. Use the filters to see moments from Gulongxia, Shenzhen and other city days.</p>
        </div>
        <div class="story-filters reveal" aria-label="Filter client photos by trip type">
          <button class="story-filter is-active" type="button" data-story-filter="all" aria-pressed="true">All moments</button>
          <button class="story-filter" type="button" data-story-filter="gulongxia" aria-pressed="false">Gulongxia</button>
          <button class="story-filter" type="button" data-story-filter="shenzhen" aria-pressed="false">Shenzhen</button>
          <button class="story-filter" type="button" data-story-filter="city" aria-pressed="false">City moments</button>
        </div>
        <div class="story-masonry" aria-live="polite">
          <figure class="story-photo-card reveal" data-story-card="gulongxia">
            <img src="images/stories/story-01.jpg" alt="Yannis and two travelers on the glass bridge at Gulongxia" loading="lazy">
            <figcaption><span>Gulongxia</span><b>Above the valley</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="gulongxia">
            <img src="images/stories/story-02.jpg" alt="Yannis and two travelers taking a selfie on the Gulongxia glass bridge" loading="lazy">
            <figcaption><span>Gulongxia</span><b>Taking it all in</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="city">
            <img src="images/stories/story-03.jpg" alt="Yannis with a family during a sweet treat stop" loading="lazy">
            <figcaption><span>City moments</span><b>A sweet stop together</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="city">
            <img src="images/stories/story-04.jpg" alt="Yannis with two travelers during an afternoon around town" loading="lazy">
            <figcaption><span>City moments</span><b>An afternoon on the go</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="city">
            <img src="images/stories/story-05.jpg" alt="Yannis with two travelers during a shopping stop" loading="lazy">
            <figcaption><span>City moments</span><b>Shopping-day smiles</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="city">
            <img src="images/stories/story-06.jpg" alt="Yannis and travelers sharing a meal around a restaurant table" loading="lazy">
            <figcaption><span>City moments</span><b>Around the table</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="gulongxia">
            <img src="images/stories/story-07.jpg" alt="Yannis and two travelers with open arms on the suspension bridge at Gulongxia" loading="lazy">
            <figcaption><span>Gulongxia</span><b>Clear skies, open arms</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="gulongxia">
            <img src="images/stories/story-08.jpg" alt="Yannis with three travelers beneath a timber canopy" loading="lazy">
            <figcaption><span>Gulongxia</span><b>A pause beneath the canopy</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="gulongxia">
            <img src="images/stories/story-09.jpg" alt="Yannis with a traveler family on the Gulongxia glass platform" loading="lazy">
            <figcaption><span>Gulongxia</span><b>Three generations on the bridge</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="shenzhen">
            <img src="images/stories/story-10.jpg" alt="Yannis and travelers outside MixC in Shenzhen" loading="lazy">
            <figcaption><span>Shenzhen</span><b>A city-center stop</b></figcaption>
          </figure>
          <figure class="story-photo-card reveal" data-story-card="shenzhen">
            <img src="images/stories/story-11.jpg" alt="Yannis with a traveling couple beside a robot at a Shenzhen technology experience" loading="lazy">
            <figcaption><span>Shenzhen</span><b>Meeting the robot barista</b></figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">The Human Side of Travel</span><h2 class="section-title">The photograph is only the beginning.</h2></div>
          <p class="section-copy">Behind every picture is a conversation, a shared decision, a local recommendation or a moment when an unfamiliar place started to feel easier.</p>
        </div>
        <div class="values-row reveal">
          <article class="value-card"><span>01</span><h3>Shared discovery</h3><p>The best days leave room for curiosity, questions and a stop that was never on the original schedule.</p></article>
          <article class="value-card"><span>02</span><h3>Comfort away from home</h3><p>Language, food, transport and local etiquette become easier when someone is beside you who knows the way.</p></article>
          <article class="value-card"><span>03</span><h3>Memories with people in them</h3><p>Landmarks provide the setting. The people around you are what make the day worth remembering.</p></article>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">Your story belongs here</span>
        <h2>Traveled with Yannis? Share the photo and moment you still remember.</h2>
        <a class="btn btn--gold" href="contact.html">Send your story</a>
      </div>
    </section>
"""


videos_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/video-hero-observatory.jpg'); background-position:center 54%;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Videos</span></div>
        <h1 class="page-title">Video Guides</h1>
        <p class="page-subtitle">Short videos from Yannis’s real tours, South China travels and practical guide work.</p>
        <div class="page-hero__footer"><span>Instagram reels</span><span>Travel tips</span><span>Local moments</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Video Library</span><h2 class="section-title">My China Entry Travel Videos</h2></div>
          <p class="section-copy">Videos open and play through Instagram. If an embed does not load because of your browser or network, use the direct link at the top of each card.</p>
        </div>
        <div class="video-grid">
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 01</span><h2>1 Day High Tech Tour</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/Dg2iFRvItMJ/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-01.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/Dg2iFRvItMJ/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 02</span><h2>Top 3 Shenzhen Breakfast</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/DgvmlGmhDKK/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-02.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/DgvmlGmhDKK/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 03</span><h2>The Eye of Shenzhen</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/DfrzUPLoQHK/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-03.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/DfrzUPLoQHK/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 04</span><h2>Shenzhen Science & Technology Museum</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/DbksLWyISCV/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-04.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/DbksLWyISCV/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 05</span><h2>Dim Sum & Cantonese Life</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/Dbh2JI2odmo/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-05.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/Dbh2JI2odmo/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 06</span><h2>A Shenzhen Local Supermarket</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/Df15AURodpC/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-06.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/Df15AURodpC/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
          <article class="video-card reveal">
            <div class="video-card__head"><div><span>Instagram Reel 07</span><h2>Shenzhen Vanke Shopping Mall</h2></div><a class="video-card__external" href="https://www.instagram.com/reel/Df9t8pYIo4G/" target="_blank" rel="noopener">Open ↗</a></div>
            <div class="video-frame" style="background-image:url('images/video-thumbnails/reel-07.jpg')">
              <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/reel/Df9t8pYIo4G/" data-instgrm-version="14"></blockquote>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap reveal">
        <span class="section-label">More than a highlight reel</span>
        <h2>Let’s turn the places you saw in a video into a route of your own.</h2>
        <a class="btn btn--gold" href="contact.html">Plan my trip</a>
      </div>
    </section>
    <script async src="https://www.instagram.com/embed.js"></script>
"""


policy_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/policy-hero-section.jpg'); background-position:center;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Entry Policy</span></div>
        <h1 class="page-title">China entry,<br>from the source.</h1>
        <p class="page-subtitle">A practical directory of official entry notices for international visitors planning a South China trip.</p>
        <div class="page-hero__footer"><span>Official-source links</span><span>Check before booking</span><span>Rules can change</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Travel Resources</span><h2 class="section-title">Know before you fly</h2></div>
          <p class="section-copy">Eligibility depends on passport nationality, route, purpose of travel and port of entry. The notices below are a starting point; always verify the current rules on the official page before paying for travel.</p>
        </div>
        <div class="policy-grid">
          <article class="policy-card reveal">
            <span class="policy-card__tag">Visa-free entry</span>
            <h2>Unilateral Visa-Free Entry</h2>
            <p>Eligible ordinary passport holders may enter under China’s unilateral visa-free policy for permitted short visits. The country list, permitted purposes and length of stay are set by current official notices.</p>
            <a href="https://en.nia.gov.cn/n147418/n147463/c183390/content.html" target="_blank" rel="noopener">National Immigration Administration <span>↗</span></a>
          </article>
          <article class="policy-card reveal">
            <span class="policy-card__tag">Transit rule</span>
            <h2>240-Hour Visa-Free Transit</h2>
            <p>Eligible travelers transiting to a third country or region may use designated ports under the 240-hour policy. Your route, onward ticket and permitted travel area must meet the current requirements.</p>
            <a href="https://en.nia.gov.cn/n147418/n147463/c183412/content.html" target="_blank" rel="noopener">National Immigration Administration <span>↗</span></a>
          </article>
          <article class="policy-card reveal">
            <span class="policy-card__tag">Arrival process</span>
            <h2>Online Arrival Card</h2>
            <p>Foreign travelers may be able to submit arrival information digitally before travel through designated official channels, reducing time at immigration clearance.</p>
            <a href="https://en.nia.gov.cn/n147418/n147463/c191530/content.html" target="_blank" rel="noopener">National Immigration Administration <span>↗</span></a>
          </article>
          <article class="policy-card reveal">
            <span class="policy-card__tag">Staying in China</span>
            <h2>Accommodation Registration</h2>
            <p>Hotels normally complete registration for foreign guests. If you stay somewhere other than a hotel, you or your host must complete local residence registration within the required time.</p>
            <a href="https://en.nia.gov.cn/n147413/c196926/content.html" target="_blank" rel="noopener">National Immigration Administration <span>↗</span></a>
          </article>
          <article class="policy-card reveal">
            <span class="policy-card__tag">At the border</span>
            <h2>Customs Baggage Declaration</h2>
            <p>Cash above the reporting threshold, restricted quantities of tobacco or alcohol, and goods for commercial use can require declaration. Check current allowances before packing.</p>
            <a href="http://english.customs.gov.cn/statics/88707c1e-aa4e-40ca-a968-bdbdbb565e4f.html" target="_blank" rel="noopener">General Administration of Customs <span>↗</span></a>
          </article>
          <article class="policy-card reveal">
            <span class="policy-card__tag">If no exemption applies</span>
            <h2>Standard Visa Application</h2>
            <p>Travelers not covered by a visa-free arrangement apply through the Chinese visa application center responsible for their place of residence.</p>
            <a href="https://www.visaforchina.cn" target="_blank" rel="noopener">Chinese Visa Application Service Centre <span>↗</span></a>
          </article>
        </div>
        <div class="policy-warning reveal">
          <b>Important: verify your own eligibility</b>
          <p>Entry policy changes frequently and can differ by nationality, itinerary and port. This site does not provide legal advice. Re-check the linked government source, your airline and the nearest Chinese embassy or consulate before finalizing travel.</p>
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">Planning Help</span><h2 class="section-title">Send me your passport country and travel dates.</h2></div>
          <p class="section-copy">I can point you to the relevant rule and help you build a practical arrival plan, but the final decision always rests with the Chinese immigration authority.</p>
        </div>
        <a class="btn btn--gold reveal" href="contact.html">Ask Yannis</a>
      </div>
    </section>
"""


contact_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/plan-my-trip-hero.jpg'); background-position:center;"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Plan My Trip</span></div>
        <h1 class="page-title">Let's make it<br>your trip.</h1>
        <p class="page-subtitle">Tell me who is traveling, when you arrive and what you hope South China feels like.</p>
        <div class="page-hero__footer"><span>Private itinerary</span><span>Direct reply</span><span>No generic package</span></div>
      </div>
    </section>

    <section class="section section--compact">
      <div class="wrap">
        <div class="section-head reveal">
          <div><span class="section-label">How It Works</span><h2 class="section-title">A straightforward planning process</h2></div>
          <p class="section-copy">No long form is required to begin. A few useful details are enough for me to understand the shape of your trip.</p>
        </div>
        <div class="process-grid reveal">
          <div class="process-step"><div class="process-step__num">01</div><h3>Get in touch</h3><p>Send your dates, group size and the places already on your mind.</p></div>
          <div class="process-step"><div class="process-step__num">02</div><h3>Talk it through</h3><p>We discuss interests, pace, food, mobility and practical constraints.</p></div>
          <div class="process-step"><div class="process-step__num">03</div><h3>Receive the plan</h3><p>You get a tailored route, timing and clear quote before confirming.</p></div>
          <div class="process-step"><div class="process-step__num">04</div><h3>Arrive and go</h3><p>Meet locally, move with confidence and leave space for the unexpected.</p></div>
        </div>
      </div>
    </section>

    <section class="section section--paper-dim">
      <div class="wrap">
        <div class="contact-grid">
          <div class="contact-copy reveal">
            <span class="section-label">Get In Touch</span>
            <h2>Tell me about<br>your trip.</h2>
            <p>Use the form, send a WhatsApp message or email directly. I will reply with questions, route suggestions and next steps.</p>
            <div class="contact-list">
              <div class="contact-row"><span>WhatsApp</span><a href="https://wa.me/8618819452014" target="_blank" rel="noopener">+86 188 1945 2014</a></div>
              <div class="contact-row"><span>Email</span><a href="mailto:kris52014@sina.com">kris52014@sina.com</a></div>
              <div class="contact-row"><span>Instagram</span><a href="https://www.instagram.com/yannisinshenzhen" target="_blank" rel="noopener">@yannisinshenzhen</a></div>
              <div class="contact-row"><span>Base</span><span>Guangdong, China</span></div>
            </div>
          </div>
          <div class="trip-form reveal">
            <form id="tripForm" action="https://formsubmit.co/kris52014@sina.com" method="POST">
              <input type="hidden" name="_subject" value="New South China Trip Inquiry — Yannis Chen Website">
              <input type="hidden" name="_template" value="table">
              <input type="hidden" name="_captcha" value="false">
              <input type="hidden" name="_next" value="https://18721587176.github.io/yannis-south-china/contact.html?sent=true">
              <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
              <h2>Start the conversation</h2>
              <p>Fields marked with * are required.</p>
              <div class="form-grid">
                <label class="form-field"><span>Full name *</span><input name="Full Name" autocomplete="name" required></label>
                <label class="form-field"><span>Email *</span><input type="email" name="Email" autocomplete="email" required></label>
                <label class="form-field"><span>Nationality</span><input name="Nationality" autocomplete="country-name"></label>
                <label class="form-field"><span>Group size</span><input name="Group Size" inputmode="numeric" placeholder="e.g. 2"></label>
                <label class="form-field"><span>Arrival date</span><input name="Arrival Date" type="date"></label>
                <label class="form-field"><span>Departure date</span><input name="Departure Date" type="date"></label>
                <label class="form-field form-field--full"><span>Interests</span><input name="Interests" placeholder="Food, history, technology, nature, photography…"></label>
                <label class="form-field form-field--full"><span>Trip details</span><textarea name="Trip Details" placeholder="Which places interest you? Any mobility, dietary or timing needs?"></textarea></label>
              </div>
              <button class="btn btn--gold" type="submit">Send trip request</button>
            </form>
            <div class="form-success" id="formSuccess">
              <span class="section-label">Message Sent</span>
              <h2>Thank you — I’ve got it.</h2>
              <p>Your inquiry has been sent directly to Yannis. She will reply by email with the next planning questions and route suggestions.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
"""


credits_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/foshan-temple.jpg');"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Photo Credits</span></div>
        <h1 class="page-title">Photo credits</h1>
        <p class="page-subtitle">Attribution for selected externally sourced destination photography.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div><span class="section-label">Attribution</span><h2 class="section-title">Wikimedia Commons</h2></div>
          <p class="section-copy">These images are used under the licenses listed below. Original image pages contain full licensing details.</p>
        </div>
        <div class="credential-grid">
          <div class="credential"><span>01</span><h3>Gulongxia Glass Platform</h3><p>Photo by NetHuzara, CC BY-SA 4.0. <a class="text-link" href="https://commons.wikimedia.org/wiki/File:Gulongxia_Glass_platform.jpg" target="_blank" rel="noopener">Source</a></p></div>
          <div class="credential"><span>02</span><h3>Foshan Ancestral Temple 12</h3><p>Photo by 钉钉, CC BY-SA 4.0. <a class="text-link" href="https://commons.wikimedia.org/wiki/File:Foshan_Ancestral_Temple_12.jpg" target="_blank" rel="noopener">Source</a></p></div>
          <div class="credential"><span>03</span><h3>Lion Dance at Foshan Ancestral Temple</h3><p>Photo by Hexocat, CC BY-SA 4.0. <a class="text-link" href="https://commons.wikimedia.org/wiki/File:%E4%BD%9B%E5%B1%B1%E7%A5%96%E5%BA%99%E7%9A%84%E9%86%92%E7%8B%AE%E8%A1%A8%E6%BC%94_(Lion_Dance_at_Foshan_Ancestral_Temple).jpg" target="_blank" rel="noopener">Source</a></p></div>
          <div class="credential"><span>04</span><h3>Dragon Performance, Ancestral Temple, Foshan</h3><p>Photo by Eduardo M. C., CC BY 2.0. <a class="text-link" href="https://commons.wikimedia.org/wiki/File:Dragon_Performance,_Ancestral_Temple,_Foshan_(5928567421).jpg" target="_blank" rel="noopener">Source</a></p></div>
        </div>
      </div>
    </section>
"""


not_found_body = """
    <section class="page-hero">
      <div class="page-hero__bg" style="background-image:url('images/shenzhen-hero.jpg');"></div>
      <div class="page-hero__shade"></div>
      <div class="page-hero__inner">
        <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Page not found</span></div>
        <h1 class="page-title">This path<br>took a detour.</h1>
        <p class="page-subtitle">The page may have moved, or the address may be incomplete.</p>
        <div class="hero-actions"><a class="btn btn--gold" href="index.html">Return home</a></div>
      </div>
    </section>
"""


def write_page(filename: str, title: str, description: str, body: str) -> None:
    output = page_shell(title, description, body, filename)
    (ROOT / filename).write_text(output, encoding="utf-8")


write_page(
    "index.html",
    "Yannis Chen · Private English Tours in South China",
    "Personal English-guided journeys through Shenzhen, Guangzhou, Gulongxia and Foshan with licensed guide Yannis Chen.",
    home_body,
)
write_page(
    "about.html",
    "About Yannis · Licensed English Tour Guide in South China",
    "Meet Yannis Chen, a licensed English-speaking guide with eight years of experience across South China.",
    about_body,
)
write_page(
    "destinations.html",
    "Destinations · Shenzhen, Guangzhou, Gulongxia & Foshan",
    "Explore Yannis Chen's curated South China destinations and private route ideas.",
    destinations_body,
)
write_page(
    "shenzhen.html",
    "Shenzhen Private Tours · Yannis Chen",
    "Private Shenzhen routes covering the city's history, technology, skyline and coast.",
    shenzhen_body,
)
write_page(
    "guangzhou.html",
    "Guangzhou Private Tours · Yannis Chen",
    "Explore old Canton, Cantonese food, historic neighborhoods and the Pearl River with Yannis.",
    guangzhou_body,
)
write_page(
    "gulongxia.html",
    "Gulongxia Canyon Tours · Yannis Chen",
    "Plan a private Gulongxia day trip with waterfall views, canyon trails and the glass bridge.",
    gulongxia_body,
)
write_page(
    "foshan.html",
    "Foshan Culture Tours · Yannis Chen",
    "Discover Foshan's Ancestral Temple, kung fu heritage, lion dance, ceramics and Shunde food.",
    foshan_body,
)
write_page(
    "stories.html",
    "Yannis & Her Travelers · Client Stories",
    "A collection of traveler stories, feedback and photographs from journeys with Yannis Chen.",
    stories_body,
)
write_page(
    "videos.html",
    "Video Guides · Yannis Chen",
    "Watch Yannis Chen's South China travel and China entry guide videos.",
    videos_body,
)
write_page(
    "policy.html",
    "China Entry Policy Resources · Yannis Chen",
    "Official-source links and practical guidance for China entry, transit and arrival rules.",
    policy_body,
)
write_page(
    "contact.html",
    "Plan Your South China Trip · Yannis Chen",
    "Tell Yannis about your South China travel dates, group and interests to start a private itinerary.",
    contact_body,
)
write_page(
    "photo-credits.html",
    "Photo Credits · Yannis Chen",
    "Attribution for selected image sources used on the Yannis Chen South China website.",
    credits_body,
)
write_page(
    "404.html",
    "Page Not Found · Yannis Chen",
    "The requested page could not be found.",
    not_found_body,
)

(ROOT / ".nojekyll").write_text("", encoding="utf-8")
print("Built 13 static HTML pages.")
