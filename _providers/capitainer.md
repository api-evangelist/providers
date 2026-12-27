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
- group: agent
  href: https://artifacts.apis.io/capitainer/well-known/capitainer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capitainer-well-known.yml
- group: other
  href: https://artifacts.apis.io/capitainer/hosts/capitainer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capitainer-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capitainer.com/wp-content/uploads/2025/11/TERMS-AND-CONDITIONS-US.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capitainer.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://capitainer.com/news/
- group: company
  title: ''
  type: Blog
  url: https://capitainer.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/capitainer/security/capitainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capitainer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capitainer.com
- group: commercial
  href: https://artifacts.apis.io/capitainer/terms/capitainer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capitainer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capitainer/privacy/capitainer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capitainer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capitainer/eligibility/capitainer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capitainer-eligibility.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.capitainer.com.
  evidence:
  - status: 0
    url: https://api.capitainer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Capitainer provides microsampling solutions for laboratory and biotechnology applications. Their product portfolio includes the Capitainer®B10, B50, B10Vanadate, SEP10, DIP70 instruments, accessories, and lab services such as sampling kit instructions and kitting support. The company focuses on enabling precise low-volume sampling for research and clinical use, offering request pricing and sample services through their website.
layout: provider
modified: '2026-10-06'
name: Capitainer
nav: Providers
network: true
overview: 'Capitainer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Microsampling, Biotechnology, Laboratory, and Instruments.


  Capitainer''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capitainer/capitainer-2026-11-03T123207.png
security:
- kind: domain-security
  name: Capitainer Domain Security
  slug: capitainer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: capitainer
tags:
- Company
- Microsampling
- Biotechnology
- Laboratory
- Instruments
website: https://capitainer.com
---
