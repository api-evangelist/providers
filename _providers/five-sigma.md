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
  href: https://artifacts.apis.io/five-sigma/llms/five-sigma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/five-sigma-llms.txt
- group: agent
  href: https://artifacts.apis.io/five-sigma/well-known/five-sigma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/five-sigma-well-known.yml
- group: other
  href: https://artifacts.apis.io/five-sigma/hosts/five-sigma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/five-sigma-hosts.yml
- group: other
  href: https://artifacts.apis.io/five-sigma/vendors/five-sigma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/five-sigma-vendors.yml
- group: auth
  href: https://artifacts.apis.io/five-sigma/security/five-sigma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/five-sigma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fivesigma.ai/
- group: company
  title: ''
  type: Blog
  url: https://fivesigma.ai/blog/
- group: company
  title: ''
  type: Press
  url: https://fivesigma.ai/press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fivesigma.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://fivesigma.ai/terms-of-use
coverage:
  checked: '2026-11-15'
  detail: The provider's website and redirects contain no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://fivesigma.ai/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: Five Sigma provides an AI-native claims management platform for insurers, MGAs, TPAs and self‑insured organizations. Their Clive™ AI automates the entire claims lifecycle, offering plug‑and‑play integrations, configurable workflows, and analytics to reduce errors, increase adjuster productivity, and achieve rapid ROI.
image: https://fivesigma.ai/wp-content/uploads/2022/02/photo-4.jpg
layout: provider
modified: '2026-11-15'
name: Five Sigma
nav: Providers
network: true
overview: 'Five Sigma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Artificial Intelligence, Claims Management, Software-as-a-Service, and Platform.


  Five Sigma''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Five Sigma Domain Security
  slug: five-sigma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: five-sigma
tags:
- Insurance
- Artificial Intelligence
- Claims Management
- Software-as-a-Service
- Platform
website: https://fivesigma.ai/
---
