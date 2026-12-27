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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RecruitBot provides an AI recruiting platform with various integrations, but no public machine‑readable API specification was found.
  name: RecruitBot API
  slug: recruitbot-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://recruitbot.com/security/
- group: design
  href: https://artifacts.apis.io/recruitbot/conformance/recruitbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recruitbot-conformance.yml
- group: other
  href: https://artifacts.apis.io/recruitbot/hosts/recruitbot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recruitbot-hosts.yml
- group: other
  href: https://artifacts.apis.io/recruitbot/vendors/recruitbot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recruitbot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recruitbot.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://recruitbot.com/help-center/
- group: auth
  title: ''
  type: Security
  url: https://recruitbot.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recruitbot.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://recruitbot.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://recruitbot.com/media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://recruitbot.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://recruitbot.com/blog/
- group: auth
  href: https://artifacts.apis.io/recruitbot/security/recruitbot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recruitbot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recruitbot/security/recruitbot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recruitbot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recruitbot/security/recruitbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recruitbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recruitbot.com/
created: '2026-12-20'
description: RecruitBot is an AI-powered recruiting platform that helps companies source, engage, and hire talent faster. Leveraging a proprietary database of over 655 million candidate profiles, it offers advanced AI search, automated outreach, analytics, and DEI filters. The service targets in‑house recruiters, hiring managers, recruiting agencies, and executive search firms, providing integrations with major ATS systems and a suite of tools to streamline the hiring workflow.
image: https://recruitbot.com/wp-content/uploads/2024/07/arbee_help-scaled.webp
layout: provider
modified: '2026-12-20'
name: RecruitBot
nav: Providers
network: true
overview: 'RecruitBot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, AI Recruiting, Candidate Sourcing, and ATS Integration.


  RecruitBot''s developer surface includes support, pricing, changelog, engineering blog, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RecruitBot Domain Security
  slug: recruitbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RecruitBot Vulnerability Disclosure
  slug: recruitbot-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: RecruitBot Trust Center
  slug: recruitbot-trust-center
  summary_line: SOC 2, GDPR
slug: recruitbot
tags:
- Recruiting
- AI Recruiting
- Candidate Sourcing
- ATS Integration
website: https://recruitbot.com/
---
