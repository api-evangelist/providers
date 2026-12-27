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
  href: https://artifacts.apis.io/omnicell/llms/omnicell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnicell-llms.txt
- group: other
  href: https://artifacts.apis.io/omnicell/hosts/omnicell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnicell-hosts.yml
- group: other
  href: https://artifacts.apis.io/omnicell/vendors/omnicell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omnicell-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omnicell.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omnicell.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://ir.omnicell.com/news/default.aspx
- group: other
  title: ''
  type: Leadership
  url: https://www.omnicell.com/leadership/
- group: auth
  href: https://artifacts.apis.io/omnicell/security/omnicell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnicell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omnicell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.omnicell.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.omnicell.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.omnicell.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.omnicell.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.omnicell.com/blog
- group: commercial
  href: https://artifacts.apis.io/omnicell/terms/omnicell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omnicell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omnicell/privacy/omnicell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnicell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omnicell/eligibility/omnicell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omnicell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/omnicell/ai-preferences/omnicell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/omnicell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/omnicell/data-license/omnicell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omnicell-data-license.yml
created: '2026-10-23'
description: Omnicell provides medication management and pharmacy automation solutions for hospitals, health systems, and retail pharmacies. Their platform includes automated dispensing cabinets, inventory optimization, and analytics to improve safety, efficiency, and compliance in medication handling. Founded in 2000, Omnicell serves thousands of facilities worldwide, integrating with electronic health records and supporting clinical workflows.
image: https://www.omnicell.com/globalassets/careers/images/omnicell-logo.png
layout: provider
modified: '2026-10-23'
name: Omnicell
nav: Providers
network: true
overview: 'Omnicell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy Management, Medication Management, Hospital Solutions, Enterprise Intelligence, and Automation.


  Omnicell''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnicell/omnicell-2026-11-03T140540.png
security:
- kind: domain-security
  name: Omnicell Domain Security
  slug: omnicell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omnicell
tags:
- Pharmacy Management
- Medication Management
- Hospital Solutions
- Enterprise Intelligence
- Automation
- Health Tech
website: https://www.omnicell.com/
---
