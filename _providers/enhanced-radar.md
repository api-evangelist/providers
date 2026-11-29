---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: Base URL, authentication, and every route in the Enhanced Radar API.
  name: Enhanced Radar API
  slug: enhanced-radar-api-2
- baseURL: https://api.enhancedradar.com
  baseurl_source: declared
  description: 'Enhanced Radar API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Enhanced Radar API
  slug: enhanced-radar-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/enhanced-radar/rules/enhanced-radar-rules.yml
  title: ''
  type: Spectral
  url: rules/enhanced-radar-rules.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/vocabulary/enhanced-radar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enhanced-radar-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/enhanced-radar/authentication/enhanced-radar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enhanced-radar-authentication.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/conformance/enhanced-radar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enhanced-radar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enhanced-radar/llms/enhanced-radar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enhanced-radar-llms.txt
- group: agent
  href: https://artifacts.apis.io/enhanced-radar/well-known/enhanced-radar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enhanced-radar-well-known.yml
- group: other
  href: https://artifacts.apis.io/enhanced-radar/hosts/enhanced-radar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enhanced-radar-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhanced-radar/vendors/enhanced-radar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enhanced-radar-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://enhancedradar.com/docs/api/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.enhancedradar.com</span
- group: auth
  href: https://artifacts.apis.io/enhanced-radar/security/enhanced-radar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhanced-radar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enhancedradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://enhancedradar.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.enhancedradar.com
- group: start
  title: ''
  type: GettingStarted
  url: https://enhancedradar.com/introducing-the-enhanced-radar-api
- group: start
  title: ''
  type: SignUp
  url: https://enhancedradar.com/introducing-the-enhanced-radar-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enhancedradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enhancedradar.com/privacy
coverage:
  checked: '2026-11-15'
  detail: Documentation is provided as markdown pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://enhancedradar.com/docs/api/api-reference/introduction.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Enhanced Radar is a San Francisco-based applied AI company building intelligent systems for aviation, the world's most complex transportation domain. Its work centers on pilot-controller communications, where the company owns the full pipeline from data collection through in-house labeling and quality assurance to produce high-quality aviation AI training datasets. Products include Pattern, an aviation operational intelligence platform; ATC.com, a live air traffic control radio service; and Y4, an aviation understanding model announced in February 2026. Enhanced Radar has demonstrated real-time detection of runway incursion risks and raised $7 million in May 2026. It is backed by DCVC and Initialized Capital. The company does not currently publish a public API, developer documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enhanced-radar.png
layout: provider
modified: '2026-07-19'
name: Enhanced Radar
nav: Providers
network: true
overview: 'Enhanced Radar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Artificial Intelligence, Air Traffic Control, and Aviation Safety.


  The Enhanced Radar catalog on APIs.io includes 1 Spectral governance ruleset.


  Enhanced Radar''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Enhanced Radar API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: enhanced-radar-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 50.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enhanced-radar/enhanced-radar-2026-07-25T213357.png
security:
- kind: authentication
  name: Enhanced Radar Authentication
  slug: enhanced-radar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enhanced Radar Domain Security
  slug: enhanced-radar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enhanced-radar
tags:
- Company
- Aviation
- Artificial Intelligence
- Air Traffic Control
- Aviation Safety
- Machine Learning
- Datasets
- Transportation
website: https://enhancedradar.com/
---
