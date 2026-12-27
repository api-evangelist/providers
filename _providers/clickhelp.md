---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/clickhelp/plans/clickhelp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickhelp-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://clickhelp.com/trust/
- group: auth
  href: https://artifacts.apis.io/clickhelp/authentication/clickhelp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickhelp-authentication.yml
- group: agent
  href: https://artifacts.apis.io/clickhelp/llms/clickhelp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickhelp-llms.txt
- group: agent
  href: https://artifacts.apis.io/clickhelp/well-known/clickhelp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clickhelp-well-known.yml
- group: other
  href: https://artifacts.apis.io/clickhelp/hosts/clickhelp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickhelp-hosts.yml
- group: other
  href: https://artifacts.apis.io/clickhelp/vendors/clickhelp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clickhelp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clickhelp.com/legal/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clickhelp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clickhelp.com/legal/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clickhelp.com/articles/clickhelp-user-manual/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clickhelp.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/clickhelp/security/clickhelp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clickhelp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clickhelp/security/clickhelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickhelp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clickhelp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clickhelp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://clickhelp.com/online-documentation-tool-pricing/
- group: company
  title: ''
  type: Blog
  url: https://clickhelp.com/clickhelp-technical-writing-blog/
- group: operate
  title: ''
  type: Support
  url: https://clickhelp.com/support/
- group: commercial
  href: https://artifacts.apis.io/clickhelp/terms/clickhelp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickhelp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickhelp/privacy/clickhelp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clickhelp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clickhelp/eligibility/clickhelp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clickhelp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clickhelp/ai-preferences/clickhelp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clickhelp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clickhelp/data-license/clickhelp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clickhelp-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://clickhelp.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.clickhelp.com/.well-known/agent-skills/index.json
created: '2026-10-20'
description: ClickHelp provides an AI‑powered documentation platform for technical writers and teams, offering cloud‑based authoring, single‑sourcing, white‑label branding, and a robust API for integrating documentation into applications. The service includes features such as full‑text search, translation management, analytics, and customizable workflows, targeting enterprises seeking to streamline their documentation processes.
image: https://clickhelp.com/wp-content/uploads/2025/07/OG-MainPage-1.webp
layout: provider
modified: '2026-10-20'
name: ClickHelp
nav: Providers
network: true
overview: 'ClickHelp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documentation, Artificial Intelligence, Software-as-a-Service, and Technical Writing.


  ClickHelp''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: ClickHelp Plans Pricing
  plan_count: 3
  slug: clickhelp-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clickhelp/clickhelp-2026-11-03T124414.png
security:
- kind: authentication
  name: ClickHelp Authentication
  slug: clickhelp-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClickHelp Domain Security
  slug: clickhelp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ClickHelp Trust Center
  slug: clickhelp-trust-center
  summary_line: SOC 2, GDPR
slug: clickhelp
tags:
- Company
- Documentation
- Artificial Intelligence
- Software-as-a-Service
- Technical Writing
website: https://clickhelp.com/
---
