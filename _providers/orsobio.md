---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/orsobio/security/orsobio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orsobio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orsobio.com/
- group: company
  title: ''
  type: About
  url: https://orsobio.com/about/
- group: other
  title: ''
  type: Science
  url: https://orsobio.com/science/
- group: other
  title: ''
  type: Pipeline
  url: https://orsobio.com/our-pipeline/
- group: other
  title: ''
  type: Team
  url: https://orsobio.com/team/
- group: company
  title: ''
  type: News
  url: https://orsobio.com/news/
- group: company
  title: ''
  type: Blog
  url: https://orsobio.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://orsobio.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orsobio.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orsobio/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OrsoBio
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/orsobio/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/orsobio_stock/
- group: agent
  href: https://artifacts.apis.io/orsobio/well-known/orsobio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orsobio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/orsobio/llms/orsobio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orsobio-llms.txt
- group: other
  href: https://artifacts.apis.io/orsobio/privacy/orsobio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orsobio-privacy-policy.yml
coverage:
  checked: '2026-08-04'
  detail: OrsoBio is a clinical-stage biopharmaceutical company with no developer program — no api., developer., docs., portal. or status. host resolves for orsobio.com, no orsobio GitHub organisation exists, and every spec path and /.well-known/ document on the corporate site is answered by a SiteGround CAPTCHA interstitial that resolves to the site's WordPress 404 page, leaving only the CMS routes at /wp-json/ that the site's own robots.txt disallows.
  evidence:
  - status: 202
    url: https://orsobio.com/openapi.json
  - status: 202
    url: https://orsobio.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/orsobio
  reason: not-a-software-company
  state: none
created: '2026-08-04'
description: 'OrsoBio is a privately held, clinical-stage biopharmaceutical company founded in 2021 and headquartered in Palo Alto, California, developing first-in-class oral therapies that restore energy homeostasis in patients living with severe metabolic disorders — obesity, type 2 diabetes, severe dyslipidemias, lipodystrophies and MASH. The name is drawn from the metabolic adaptability of bears ("orso" in Italian). Its pipeline is led by three mitochondrial protonophores — TLC-6740, TLC-1180 and TLC-1235 — intended to increase energy expenditure and improve metabolic and cardiovascular health, alongside an LXR inverse agonist (TLC-2716) for severe hypertriglyceridemia and MASH, an ACC2 inhibitor (TLC-3595) for insulin sensitivity in type 2 diabetes, and an ACMSD inhibitor to augment NAD+ biosynthesis in metabolic and inflammatory liver and kidney disorders. The company closed an oversubscribed $67 million Series B in September 2024, co-led by Ascenta Capital and Woodline Partners with
  participation from Samsara BioCapital, Enavate Sciences and Longitude Capital. OrsoBio publishes a corporate site covering its science, pipeline, team, board, publications, events and press releases, but runs no developer program: no API documentation, no SDKs, no developer portal, no GitHub organisation and no machine-readable API contract of any kind. The only machine-readable surface on orsobio.com is the site''s own WordPress CMS route index, which the site''s robots.txt explicitly disallows at /wp-json/ and which is therefore not harvested or catalogued here.'
image: https://orsobio.com/wp-content/uploads/2022/10/orso-bio.png
layout: provider
modified: '2026-08-04'
name: OrsoBio
nav: Providers
network: true
overview: 'OrsoBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Metabolic Disease.


  OrsoBio''s developer surface includes product news, engineering blog, and 15 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orsobio/orsobio-2026-08-07T190952.png
security:
- kind: domain-security
  name: OrsoBio Domain Security
  slug: orsobio-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: orsobio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Metabolic Disease
- Obesity
- Clinical Trials
- Drug Development
- Healthcare
website: https://orsobio.com/
---
