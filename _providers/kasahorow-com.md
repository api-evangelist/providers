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
- group: agent
  href: https://artifacts.apis.io/kasahorow-com/llms/kasahorow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kasahorow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kasahorow-com/hosts/kasahorow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kasahorow-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kasahorow-com/security/kasahorow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasahorow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kasahorow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kasahorow.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kasahorow.com/terms
- group: company
  title: ''
  type: About
  url: https://kasahorow.com/about
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kasahorow.com/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Kasahorow is a multilingual platform that helps users honor loved ones by creating personalized messages in over 100 languages. It offers tools for individuals, families, and organizations to express gratitude, share stories, and preserve cultural heritage through language learning and community engagement. The service includes web and mobile applications, multilingual content, and resources for personal and professional development.
image: https://kasahorow.com/kasahorow_com.png
layout: provider
modified: '2026-11-13'
name: kasahorow
nav: Providers
network: true
overview: kasahorow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Language, Education, Community, Platform, and Multilingual.
random_paper: 19
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kasahorow-com/kasahorow-com-2026-12-08T222458.png
security:
- kind: domain-security
  name: kasahorow Domain Security
  slug: kasahorow-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kasahorow-com
tags:
- Language
- Education
- Community
- Platform
- Multilingual
website: https://kasahorow.com/
---
