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
- group: agent
  href: https://artifacts.apis.io/oathready-ca/llms/oathready-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oathready-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/oathready-ca/hosts/oathready-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oathready-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/oathready-ca/vendors/oathready-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oathready-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oathready-ca/security/oathready-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oathready-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oathready.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://oathready.ca/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oathready.ca/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oathready.ca/terms
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are rendered client‑side JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://oathready.ca/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: OathReady provides a free, comprehensive practice platform for the Canadian citizenship test. It offers over 570 practice questions across multiple topics, flashcards, progress analytics, and bilingual support in English and French. All resources are sourced from the official government guide and are available without any subscription or payment, helping future Canadians prepare confidently for citizenship.
image: https://oathready.ca/en/opengraph-image?dce8d57c6dfe97ac
layout: provider
modified: '2026-11-20'
name: Oath Ready
nav: Providers
network: true
overview: 'Oath Ready is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Citizenship, Free, Practice, and Canada.


  The Oath Ready catalog on APIs.io includes 1 Spectral governance ruleset.


  Oath Ready''s developer surface includes documentation and 7 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Oath Ready API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: oathready-ca-rules
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oath Ready Domain Security
  slug: oathready-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oathready-ca
tags:
- Education
- Citizenship
- Free
- Practice
- Canada
website: https://oathready.ca/
---
