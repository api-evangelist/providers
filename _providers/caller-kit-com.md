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
    agent_skills: documented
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CallerKit provides a Caller ID API and global phone lookup service as described on the documentation page.
  name: CallerKit API
  slug: callerkit-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/caller-kit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/caller-kit-com/well-known/caller-kit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caller-kit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/caller-kit-com/hosts/caller-kit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caller-kit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/caller-kit-com/vendors/caller-kit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caller-kit-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/callerkit01
- group: auth
  href: https://artifacts.apis.io/caller-kit-com/security/caller-kit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caller-kit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caller-kit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://caller-kit.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://caller-kit.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://caller-kit.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://caller-kit.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caller-kit.com/page/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caller-kit.com/page/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://caller-kit.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/caller-kit-com/terms/caller-kit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caller-kit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caller-kit-com/privacy/caller-kit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caller-kit-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caller-kit-com/eligibility/caller-kit-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caller-kit-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caller-kit-com/ai-preferences/caller-kit-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caller-kit-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caller-kit-com/data-license/caller-kit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caller-kit-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://caller-kit.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: CallerKit provides a Caller ID API and global phone lookup service, offering access to a database of over 3 billion phone numbers with verified contact names and aliases. The platform supports real‑time search by number, name, or email, bulk verification, and enriched data delivery for developers, CRMs, verification systems, and other applications. Features include fast, scalable lookups, rate‑limited API access, detailed analytics, and secure encrypted data handling.
image: https://caller-kit.com/assets/imgs/og-image.png
layout: provider
modified: '2026-10-30'
name: caller-kit-com
nav: Providers
network: true
overview: 'caller-kit-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Phone Lookup, Caller ID, and Data Enrichment.


  caller-kit-com''s developer surface includes documentation, API reference, pricing, and 16 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: unknown
    skills: unknown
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
screenshot: https://apis.io/screenshots/caller-kit-com/caller-kit-com-2026-11-03T123029.png
security:
- kind: domain-security
  name: caller-kit-com Domain Security
  slug: caller-kit-com-domain-security
  summary_line: TLSv1.3
slug: caller-kit-com
tags:
- Company
- Phone Lookup
- Caller ID
- Data Enrichment
website: https://caller-kit.com/
---
