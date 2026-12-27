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
  href: https://artifacts.apis.io/corvus-robotics/llms/corvus-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corvus-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/corvus-robotics/hosts/corvus-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corvus-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/corvus-robotics/vendors/corvus-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corvus-robotics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corvus-robotics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corvus-robotics.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.corvus-robotics.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corvus-robotics
- group: auth
  href: https://artifacts.apis.io/corvus-robotics/security/corvus-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvus-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corvus-robotics.com/
- group: commercial
  href: https://artifacts.apis.io/corvus-robotics/terms/corvus-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corvus-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corvus-robotics/privacy/corvus-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corvus-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corvus-robotics/eligibility/corvus-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corvus-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corvus-robotics/ai-preferences/corvus-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corvus-robotics-ai-preferences.yml
coverage:
  checked: '2026-10-11'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.corvus-robotics.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Corvus Robotics provides autonomous warehouse inventory management solutions using AI‑powered drones and robotics. Their platform, including Corvus One, Cold Chain, and Trident, enables real‑time inventory tracking, cold‑chain monitoring, and automated material handling for Fortune 500 enterprises across North America. The company focuses on reducing labor costs, increasing accuracy, and improving supply‑chain efficiency through advanced perception and navigation technologies.
image: https://www.corvus-robotics.com/imgs/og-home.jpg
layout: provider
modified: '2026-10-11'
name: Corvus Robotics
nav: Providers
network: true
overview: Corvus Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Warehouse, and Inventory.
random_paper: 28
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corvus-robotics/corvus-robotics-2026-11-03T125405.png
security:
- kind: domain-security
  name: Corvus Robotics Domain Security
  slug: corvus-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corvus-robotics
tags:
- Company
- Robotics
- Artificial Intelligence
- Warehouse
- Inventory
- Automation
website: https://www.corvus-robotics.com/
---
