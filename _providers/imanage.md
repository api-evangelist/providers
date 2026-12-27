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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.imanage.com/cloud/idm-quickstart-help/en-US/
- group: agent
  href: https://artifacts.apis.io/imanage/llms/imanage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imanage-llms.txt
- group: agent
  href: https://artifacts.apis.io/imanage/well-known/imanage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imanage-well-known.yml
- group: other
  href: https://artifacts.apis.io/imanage/hosts/imanage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imanage-hosts.yml
- group: other
  href: https://artifacts.apis.io/imanage/vendors/imanage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imanage-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://imanage.com/imanage-products/the-imanage-platform/security/
- group: company
  title: ''
  type: Newsroom
  url: https://imanage.com/resources/resource-center/news/?sort=date
- group: docs
  title: ''
  type: Documentation
  url: https://docs.imanage.com/
- group: auth
  href: https://artifacts.apis.io/imanage/security/imanage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imanage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imanage.com
- group: operate
  title: ''
  type: Support
  url: https://imanage.com/resources/success-services/support/
- group: company
  title: ''
  type: Blog
  url: https://imanage.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imanage.com/about/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imanage.com/about/privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/imanage/terms/imanage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imanage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imanage/eligibility/imanage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imanage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imanage/ai-preferences/imanage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imanage-ai-preferences.yml
- group: other
  href: https://artifacts.apis.io/imanage/privacy/imanage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imanage-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/imanage/data-license/imanage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imanage-data-license.yml
created: '2026-10-24'
description: iManage is the leading AI‑powered knowledge work platform for legal and professional services. It manages, organizes, and activates corporate knowledge, enabling smarter decisions while securely connecting people and AI. The solution offers document management, collaboration tools, and AI‑driven insights to streamline workflows across firms.
image: https://imanage.com/media/1qnpbc2x/imanage-logo.png?format=webp&v=1dd13ebf7af8360
layout: provider
modified: '2026-10-24'
name: iManage
nav: Providers
network: true
overview: 'iManage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Work, Legal Tech, and Professional Services.


  iManage''s developer surface includes getting-started guide, documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imanage/imanage-2026-11-03T133656.png
security:
- kind: domain-security
  name: iManage Domain Security
  slug: imanage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imanage
tags:
- Company
- Artificial Intelligence
- Knowledge Work
- Legal Tech
- Professional Services
website: https://imanage.com
---
