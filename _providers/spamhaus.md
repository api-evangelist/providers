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
api_count: 1
apis:
- description: Spamhaus provides blocklist lookup services; API details are not publicly documented.
  name: Spamhaus API
  slug: spamhaus-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/spamhaus/well-known/spamhaus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spamhaus-security.txt
- group: agent
  href: https://artifacts.apis.io/spamhaus/well-known/spamhaus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spamhaus-well-known.yml
- group: other
  href: https://artifacts.apis.io/spamhaus/hosts/spamhaus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spamhaus-hosts.yml
- group: other
  href: https://artifacts.apis.io/spamhaus/vendors/spamhaus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spamhaus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spamhaus.org/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spamhaus.org/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/spamhaus/security/spamhaus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spamhaus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spamhaus.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.spamhaus.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spamhaus.org/resource-hub/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spamhaus.org/about-the-research/
- group: operate
  title: ''
  type: Support
  url: https://www.spamhaus.org/faqs/
- group: company
  title: ''
  type: Blog
  url: https://www.spamhaus.org/events/
- group: commercial
  href: https://artifacts.apis.io/spamhaus/terms/spamhaus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spamhaus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spamhaus/privacy/spamhaus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spamhaus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spamhaus/eligibility/spamhaus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spamhaus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spamhaus/ai-preferences/spamhaus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spamhaus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spamhaus/data-license/spamhaus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spamhaus-data-license.yml
created: '2026-10-28'
description: Spamhaus is an international non‑profit organization that tracks email spam and related cyber‑threats. It operates globally recognized blocklists such as the DNSBL, provides reputation data, and offers tools and services to help ISPs, email providers, and security teams protect their networks from spam, phishing, and malware. Through its research and data services, Spamhaus strengthens trust and safety across the internet.
layout: provider
modified: '2026-10-28'
name: Spamhaus
nav: Providers
network: true
overview: 'Spamhaus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Anti-Spam, Reputation, and DNSBL.


  Spamhaus'' developer surface includes documentation, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spamhaus/spamhaus-2026-11-03T143613.png
security:
- kind: domain-security
  name: Spamhaus Domain Security
  slug: spamhaus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spamhaus
tags:
- Company
- Security
- Anti-Spam
- Reputation
- DNSBL
website: https://spamhaus.org/
---
