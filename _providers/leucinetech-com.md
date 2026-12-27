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
  href: https://artifacts.apis.io/leucinetech-com/llms/leucinetech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leucinetech-com-llms.txt
- group: other
  href: https://artifacts.apis.io/leucinetech-com/hosts/leucinetech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leucinetech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leucinetech-com/vendors/leucinetech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leucinetech-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.leucine.io/customers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leucine.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeucineTech
- group: auth
  href: https://artifacts.apis.io/leucinetech-com/security/leucinetech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leucinetech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leucinetech.com/
- group: other
  href: https://artifacts.apis.io/leucinetech-com/privacy/leucinetech-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leucinetech-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://support.leucine.io/mcp
  - status: 200
    url: https://leucinetech.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Leucine offers an integrated AI‑powered platform that combines manufacturing execution, quality management, and laboratory execution for pharmaceutical companies. The platform provides AI‑driven batch execution, real‑time OTIF tracking, digital logbooks, compliance automation, and environmental monitoring to help pharma manufacturers plan, execute, and optimize each batch.
image: https://cdn.prod.website-files.com/67ac6107a20267663269af6d/67d7c1c98e3ee005ed0372ac_OG%20_%20Home%20Page.png
layout: provider
modified: '2026-10-24'
name: Leucine
nav: Providers
network: true
overview: 'Leucine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharma, Manufacturing Execution System, Quality Management System, Laboratory Execution System, and Artificial Intelligence.


  Leucine''s developer surface includes support and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 12.1
      score: 6.2
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leucinetech-com/leucinetech-com-2026-11-03T134845.png
security:
- kind: domain-security
  name: Leucine Domain Security
  slug: leucinetech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leucinetech-com
tags:
- Pharma
- Manufacturing Execution System
- Quality Management System
- Laboratory Execution System
- Artificial Intelligence
- Compliance
website: https://leucinetech.com/
---
