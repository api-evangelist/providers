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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vocality-health/hosts/vocality-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vocality-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/vocality-health/vendors/vocality-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vocality-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vocality-health/security/vocality-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vocality-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vocalityhealth.com
coverage:
  checked: '2026-12-24'
  detail: 'www.vocalityhealth.com is a single-page Lovable marketing site (rendered text only, nav anchors #features/#how-it-works, CTAs to founders@vocalityhealth.com) with no docs, API reference, llms.txt, robots or legal pages, and api./docs. subdomains do not resolve.'
  evidence:
  - status: 200
    url: https://www.vocalityhealth.com/
  - status: 404
    url: https://www.vocalityhealth.com/llms.txt
  - status: 404
    url: https://www.vocalityhealth.com/sitemap.xml
  - status: 404
    url: https://www.vocalityhealth.com/privacy
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vocality Health is a Y Combinator-backed healthcare voice AI company offering clinical interpretation (real-time medical interpretation across many languages with medical-terminology precision) and voice AI agents that answer patient calls and handle actions such as appointment scheduling, prescription refills and basic inquiries for hospitals and clinics. Its public site is a marketing page with a free-trial contact flow; it publishes no developer program, API documentation or machine-readable contract.
image: https://www.vocalityhealth.com/lovable-uploads/e1720ab8-7479-4133-8cff-4edb2faa48f7.png
layout: provider
modified: '2026-12-24'
name: Vocality Health
nav: Providers
network: true
overview: Vocality Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Voice AI, Medical Interpretation, and Artificial Intelligence.
random_paper: 30
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vocality Health Domain Security
  slug: vocality-health-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vocality-health
tags:
- Company
- Healthcare
- Voice AI
- Medical Interpretation
- Artificial Intelligence
- Conversational AI
- Y Combinator
website: https://www.vocalityhealth.com
---
