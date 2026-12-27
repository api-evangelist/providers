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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/appx/hosts/appx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appx-hosts.yml
- group: build
  href: https://artifacts.apis.io/appx/integrations/appx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/appx-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/appx/security/appx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appx.co.in/
- group: start
  title: ''
  type: Login
  url: https://app.appx.co.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appx.co.in/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appx.co.in/terms-conditions/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@appxofficial
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/appxforcreators/
coverage:
  checked: '2026-12-09'
  detail: appx.co.in is a Webflow marketing site whose only routes are feature, legal and demo-booking pages (/api/, /docs/, /developers/ and /pricing/ all 404, no llms.txt or sitemap), api./docs./developer. subdomains do not resolve, and the app.appx.co.in login host is a LeadConnector (GoHighLevel) funnel rather than an API surface.
  evidence:
  - status: 200
    url: https://appx.co.in/
  - status: 404
    url: https://appx.co.in/api/
  - status: 404
    url: https://appx.co.in/docs/
  - status: 404
    url: https://appx.co.in/developers/
  - status: 404
    url: https://appx.co.in/pricing/
  - status: 404
    url: https://appx.co.in/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: AppX is an Indian technology platform, operated by Creator Economy Tech Private Limited (Noida) and backed by Y Combinator, that gives educators and creators their own branded website, Android, iOS and desktop apps to sell courses, live classes and webinars, test series, e-books, memberships, paid communities and podcasts, with DRM content security, low-latency live streaming and marketing tools such as WhatsApp Business API messaging, coupons and SMS/email campaigns. Its privacy policy is issued in the name of Kaksha, Inc. AppX publishes no public developer API, documentation or machine-readable contract.
layout: provider
modified: '2026-12-09'
name: AppX
nav: Providers
network: true
overview: 'AppX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Creator Economy, Online Courses, and Live Streaming.


  AppX''s developer surface includes YouTube channel and 8 more developer resources.'
plans:
- name: AppX Plans Pricing
  plan_count: 0
  slug: appx-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AppX Domain Security
  slug: appx-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: appx
tags:
- Company
- Education
- Creator Economy
- Online Courses
- Live Streaming
- Mobile App
- India
website: https://appx.co.in/
---
