---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Search B2B creators, brands, newsletters and podcasts.
  name: B2B Influencers API
  slug: b2b-influencers-api
- description: B2B Influencer Marketing API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: B2B Influencer Marketing API
  slug: b2binfluencer-marketing-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/b2binfluencer-marketing/rules/b2binfluencer-marketing-rules.yml
  title: ''
  type: Spectral
  url: rules/b2binfluencer-marketing-rules.yml
- group: design
  href: https://artifacts.apis.io/b2binfluencer-marketing/vocabulary/b2binfluencer-marketing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/b2binfluencer-marketing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/b2binfluencer-marketing/conformance/b2binfluencer-marketing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/b2binfluencer-marketing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/b2binfluencer-marketing/llms/b2binfluencer-marketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/b2binfluencer-marketing-llms.txt
- group: other
  href: https://artifacts.apis.io/b2binfluencer-marketing/hosts/b2binfluencer-marketing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/b2binfluencer-marketing-hosts.yml
- group: other
  href: https://artifacts.apis.io/b2binfluencer-marketing/vendors/b2binfluencer-marketing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/b2binfluencer-marketing-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://b2binfluencer.marketing/influencers/leadership/
- group: auth
  href: https://artifacts.apis.io/b2binfluencer-marketing/security/b2binfluencer-marketing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b2binfluencer-marketing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://b2binfluencer.marketing
- group: docs
  title: ''
  type: Documentation
  url: https://b2binfluencer.marketing/for-agents/
- group: docs
  title: ''
  type: APIReference
  url: https://b2binfluencer.marketing/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://b2binfluencer.marketing/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://b2binfluencer.marketing/privacy/
coverage:
  checked: '2026-12-22'
  detail: OpenAPI JSON fetched but not saved as a valid file
  evidence:
  - status: 200
    url: https://b2binfluencer.marketing/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: B2B Influencers API offers a free, read‑only searchable directory of thousands of B2B creators, newsletters, podcasts, and the brands that sponsor them. The platform provides detailed profiles, including topics covered, audience reach, and sponsorship information, and allows bulk data downloads in JSON and JSONL formats. Updated twice daily from publicly available sources, the service requires no API key and is designed for market research, partnership scouting, and AI‑agent integration, helping users discover and engage with relevant B2B influencers efficiently.
image: https://b2binfluencer.marketing/assets/icon-512.png
layout: provider
modified: '2026-12-21'
name: B2B Influencer Marketing
nav: Providers
network: true
overview: 'B2B Influencer Marketing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Influencers, Creators, and Marketing.


  The B2B Influencer Marketing catalog on APIs.io includes 1 Spectral governance ruleset.


  B2B Influencer Marketing''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: B2B Influencer Marketing API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: b2binfluencer-marketing-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: B2B Influencer Marketing Domain Security
  slug: b2binfluencer-marketing-domain-security
  summary_line: TLSv1.3
slug: b2binfluencer-marketing
tags:
- Company
- B2B
- Influencers
- Creators
- Marketing
website: https://b2binfluencer.marketing
---
