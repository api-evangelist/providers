---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/obvious/plans/obvious-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obvious-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/obvious/changelog/obvious-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/obvious-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.obvious.ai/security
- group: auth
  href: https://artifacts.apis.io/obvious/authentication/obvious-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obvious-authentication.yml
- group: agent
  href: https://artifacts.apis.io/obvious/llms/obvious-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obvious-llms.txt
- group: other
  href: https://artifacts.apis.io/obvious/hosts/obvious-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obvious-hosts.yml
- group: other
  href: https://artifacts.apis.io/obvious/vendors/obvious-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obvious-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.obvious.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.obvious.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.obvious.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.obvious.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.obvious.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://obvious.ai/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.obvious.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.obvious.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.obvious.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.obvious.ai/
- group: auth
  href: https://artifacts.apis.io/obvious/security/obvious-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/obvious-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/obvious/security/obvious-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obvious-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obvious.ai/
- group: commercial
  href: https://artifacts.apis.io/obvious/terms/obvious-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/obvious-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/obvious/privacy/obvious-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/obvious-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/obvious/compliance/obvious-compliance.yml
  title: ''
  type: Attestations
  url: compliance/obvious-compliance.yml
- group: other
  href: https://artifacts.apis.io/obvious/eligibility/obvious-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/obvious-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/obvious/ai-preferences/obvious-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/obvious-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/obvious/data-license/obvious-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/obvious-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: Obvious provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://obvious.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Obvious is a technology company focused on providing advanced data analytics and AI-driven insights for businesses. Founded by a collective of seasoned entrepreneurs, the company leverages cutting‑edge machine learning models to transform raw data into actionable intelligence, helping clients optimize operations, improve decision‑making, and drive growth. Obvious offers a suite of APIs that enable seamless integration of its analytics platform into existing workflows, delivering real‑time dashboards, predictive modeling, and customizable reporting tools. The firm is committed to transparency, security, and scalability, ensuring that its services meet the rigorous demands of enterprise environments while remaining accessible to developers through comprehensive documentation and robust support.
image: https://obvious-marketing-assets.s3.amazonaws.com/marketing/og/og-home.jpg
layout: provider
modified: '2026-10-24'
name: Obvious
nav: Providers
network: true
overview: 'Obvious is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Artificial Intelligence, and Enterprise.


  Obvious'' developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Obvious Plans Pricing
  plan_count: 6
  slug: obvious-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/obvious/obvious-2026-11-03T140427.png
security:
- kind: authentication
  name: Obvious Authentication
  slug: obvious-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Obvious Domain Security
  slug: obvious-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Obvious Trust Center
  slug: obvious-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: obvious
tags:
- Company
- Data Analytics
- Artificial Intelligence
- Enterprise
website: https://obvious.ai/
---
