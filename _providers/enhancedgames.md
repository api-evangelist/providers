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
    agentic_commerce: platform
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
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/enhancedgames/llms/enhancedgames-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enhancedgames-llms.txt
- group: agent
  href: https://artifacts.apis.io/enhancedgames/well-known/enhancedgames-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enhancedgames-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enhanced.com/agreements/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enhanced.com/agreements/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.enhanced.com/newsroom
- group: other
  href: https://artifacts.apis.io/enhancedgames/hosts/enhancedgames-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/enhancedgames-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhancedgames/vendors/enhancedgames-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/enhancedgames-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enhancedgames/security/enhancedgames-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhancedgames-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enhanced.com/
coverage:
  detail: No public API specifications or documentation were found after probing known hosts; the company appears to offer health and wellness services without a software API.
  evidence:
  - status: 404
    url: https://api.enhanced.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Enhanced is a health‑focused company offering clinician‑prescribed peptide programs, supplements, and wellness pathways. Their website showcases a range of peptide stacks, longevity and vitality pathways, and a shop for health products. The company also runs an online gaming portal and provides scientific content for athletes and the general public.
image: https://framerusercontent.com/images/L27wBVHjc8XIP3sns60POcVI.png
layout: provider
modified: '2026-12-01'
name: Enhanced
nav: Providers
network: true
overview: Enhanced is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Wellness, Gaming, Science, and Peptides.
random_paper: 27
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enhanced Domain Security
  slug: enhancedgames-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enhancedgames
tags:
- Health
- Wellness
- Gaming
- Science
- Peptides
website: https://www.enhanced.com/
---
