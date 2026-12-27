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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/charterup/vendors/charterup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charterup-vendors.yml
- group: agent
  href: https://artifacts.apis.io/charterup/llms/charterup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/charterup-llms.txt
- group: other
  href: https://artifacts.apis.io/charterup/hosts/charterup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charterup-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charterup.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charterup.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.charterup.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.charterup.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.charterup.com/
- group: auth
  href: https://artifacts.apis.io/charterup/security/charterup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charterup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.charterup.com
- group: commercial
  href: https://artifacts.apis.io/charterup/terms/charterup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charterup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charterup/privacy/charterup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charterup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/charterup/eligibility/charterup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charterup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/charterup/ai-preferences/charterup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/charterup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/charterup/data-license/charterup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/charterup-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: Developer portal at https://www.charterup.com/developers returns HTML with no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://www.charterup.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: CharterUP provides on-demand charter bus services and long‑term transportation programs for groups, corporations, schools, nonprofits, and government agencies across the United States. Their platform connects customers with a nationwide network of vetted bus operators, offering solutions ranging from single‑trip charters to recurring shuttle services, with features like real‑time tracking, digital ticketing, and a dedicated operations dashboard. Over 100,000 customers rely on CharterUP for reliable, transparent, and safe group travel.
image: https://www.charterup.com/wp-content/uploads/2023/04/255260904_2609350742541689_7808786894229253868_n.jpeg
layout: provider
modified: '2026-10-08'
name: Charterup
nav: Providers
network: true
overview: 'Charterup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, On-Demand, Bus, and Software-as-a-Service.


  Charterup''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charterup/charterup-2026-11-03T123908.png
security:
- kind: domain-security
  name: Charterup Domain Security
  slug: charterup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: charterup
tags:
- Company
- Transportation
- On-Demand
- Bus
- Software-as-a-Service
website: https://www.charterup.com
---
