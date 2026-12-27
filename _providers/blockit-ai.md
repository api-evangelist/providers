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
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blockit.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.blockit.com/signup
- group: agent
  href: https://artifacts.apis.io/blockit-ai/llms/blockit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockit-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/blockit-ai/well-known/blockit-ai-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blockit-ai-security-security.txt
- group: agent
  href: https://artifacts.apis.io/blockit-ai/well-known/blockit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockit-ai/hosts/blockit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockit-ai/vendors/blockit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockit-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blockit-ai/security/blockit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockit.com
- group: company
  title: ''
  type: Blog
  url: https://www.blockit.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockit.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.blockit.com/contact
- group: commercial
  href: https://artifacts.apis.io/blockit-ai/terms/blockit-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blockit-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blockit-ai/privacy/blockit-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blockit-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blockit-ai/eligibility/blockit-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blockit-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blockit-ai/ai-preferences/blockit-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blockit-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blockit-ai/data-license/blockit-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blockit-ai-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.blockit.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Blockit AI provides an AI‑powered scheduling assistant that automates calendar management, meeting coordination, and time‑zone handling for individuals and teams. Leveraging natural language understanding, Blockit can parse conversational requests, suggest optimal meeting times, and integrate with major calendar platforms. The service targets productivity‑focused users and enterprises seeking to reduce the friction of scheduling, offering a free tier and paid plans with advanced features such as team collaboration, analytics, and custom integrations. Backed by Sequoia Capital, Blockit aims to become the go‑to virtual assistant for time management.
image: https://www.blockit.com/assets/og-blockit.png
layout: provider
modified: '2026-10-23'
name: Blockit AI
nav: Providers
network: true
overview: 'Blockit AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Scheduling, Productivity, and Calendar.


  Blockit AI''s developer surface includes signup flow, engineering blog, support, and 15 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 18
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blockit-ai/blockit-ai-2026-11-03T122004.png
security:
- kind: domain-security
  name: Blockit AI Domain Security
  slug: blockit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blockit-ai
tags:
- Company
- Artificial Intelligence
- Scheduling
- Productivity
- Calendar
website: https://www.blockit.com
---
