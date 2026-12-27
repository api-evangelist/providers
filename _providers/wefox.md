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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wefox/security/wefox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wefox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wefox.com
- group: company
  title: ''
  type: About
  url: https://www.wefox.com/about
- group: other
  title: ''
  type: Leadership
  url: https://www.wefox.com/about/leadership
- group: company
  title: ''
  type: Newsroom
  url: https://www.wefox.com/newsroom
- group: other
  title: ''
  type: Austria
  url: https://www.wefox.com/wefox-austria
- group: other
  title: ''
  type: Switzerland
  url: https://www.wefox.com/wefox-switzerland
- group: other
  title: ''
  type: Germany
  url: https://www.wefox.com/de-de
- group: other
  title: ''
  type: Imprint
  url: https://www.wefox.com/imprint
- group: commercial
  title: ''
  type: Privacy
  url: https://www.wefox.com/privacy
- group: commercial
  title: ''
  type: Terms
  url: https://www.wefox.com/taf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wefox
- group: other
  href: https://artifacts.apis.io/wefox/privacy/wefox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wefox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wefox/eligibility/wefox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wefox-eligibility.yml
created: '2026-05-25'
description: wefox is a Berlin-headquartered digital insurance distribution platform that connects insurance carriers, brokers, and end customers through a single technology stack. Founded in 2014 and originally known as FinanceFox, the company operates across Germany, Austria, Switzerland, Italy, the Netherlands, Spain, and France, selling personal-lines products such as motor, home, liability, life, and commercial insurance via its in-house carrier (wefox Insurance) and a network of independent brokers. wefox positions itself as an "indirect" insurtech — meaning it distributes through human advisors augmented by software rather than selling direct-to-consumer — and has historically been one of Europe's most highly funded insurtech companies, with backing from Mubadala, Target Global, Salesforce Ventures, OMERS Ventures, Eurazeo, Mountain Partners, and others. The platform itself is a multi-tenant SaaS used by brokers and agents to manage customer relationships, quote and bind policies
  across multiple carriers, handle claims, and trigger commissions. wefox does not publish a public developer portal, OpenAPI specifications, SDKs, or a github.com/wefox organization; integration with the wefox platform is carrier-, broker-, and partner-mediated rather than self-service, and there is no Tier-1 developer surface to document. This repo profiles wefox as an insurance distribution business and tracks any future move toward a public API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wefox.png
layout: provider
modified: '2026-05-25'
name: wefox
nav: Providers
network: true
overview: 'wefox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Digital Insurance, Insurance Distribution, and Broker Platform.


  wefox''s developer surface includes privacy policy, terms of service, and 12 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 8.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wefox/wefox-2026-06-20T201342.png
security:
- kind: domain-security
  name: wefox Domain Security
  slug: wefox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wefox
tags:
- Insurance
- Insurtech
- Digital Insurance
- Insurance Distribution
- Broker Platform
- Auto Insurance
- Home Insurance
- Liability Insurance
- Life Insurance
- Commercial Insurance
- Europe
- Germany
- Berlin
- Financial Services
website: https://www.wefox.com
---
