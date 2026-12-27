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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://joshwoodcolour.com
- group: company
  title: ''
  type: Blog
  url: https://joshwoodcolour.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://joshwoodcolour.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://joshwoodcolour.com/account/register
- group: start
  title: ''
  type: Login
  url: https://joshwoodcolour.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joshwoodcolour.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joshwoodcolour.com/pages/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/josh-wood-colour/security/josh-wood-colour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/josh-wood-colour-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/josh-wood-colour/terms/josh-wood-colour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/josh-wood-colour-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/josh-wood-colour/privacy/josh-wood-colour-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/josh-wood-colour-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/josh-wood-colour/eligibility/josh-wood-colour-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/josh-wood-colour-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/josh-wood-colour/data-license/josh-wood-colour-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/josh-wood-colour-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://joshwoodcolour.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Josh Wood Colour is a UK-based at-home hair colour brand founded by celebrity colourist Josh Wood, selling permanent and semi-permanent hair dye, root touch-up, gloss, toners, blonde and grey-blending products, and haircare direct to consumers through a Shopify-powered online store at joshwoodcolour.com. The brand pairs its retail catalogue with a free personalised colour-matching consultation service and editorial hair-care advice. It was surfaced as a portfolio company of Index Ventures and added to the API Evangelist network. As a consumer retail e-commerce brand it exposes no public developer API, OpenAPI, or documentation surface; this profile captures its web identity, security posture, and customer-facing properties.
image: https://cdn.shopify.com/s/files/1/0266/7223/4576/files/josh-wood-logo_1200x1200.png
layout: provider
modified: '2026-07-19'
name: Josh Wood Colour
nav: Providers
network: true
overview: 'Josh Wood Colour is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Hair Colour, and Beauty.


  Josh Wood Colour''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/josh-wood-colour/josh-wood-colour-2026-07-25T223249.png
security:
- kind: domain-security
  name: Josh Wood Colour Domain Security
  slug: josh-wood-colour-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: josh-wood-colour
tags:
- Company
- Retail
- E-Commerce
- Hair Colour
- Beauty
- Consumer Goods
- Shopify
- Direct to Consumer
website: https://joshwoodcolour.com
---
