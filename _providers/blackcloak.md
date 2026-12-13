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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for Blackcloak's digital executive protection platform
  name: Blackcloak API
  slug: blackcloak-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/blackcloak/well-known/blackcloak-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackcloak-security.txt
- group: agent
  href: https://artifacts.apis.io/blackcloak/well-known/blackcloak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackcloak-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.blackcloak.io/
- group: auth
  href: https://artifacts.apis.io/blackcloak/security/blackcloak-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blackcloak-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/blackcloak/hosts/blackcloak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackcloak-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackcloak/vendors/blackcloak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackcloak-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://blackcloak.io/leadership/
- group: auth
  href: https://artifacts.apis.io/blackcloak/security/blackcloak-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blackcloak-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blackcloak/security/blackcloak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackcloak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackcloak/security/blackcloak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackcloak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackcloak.io
- group: docs
  title: ''
  type: Documentation
  url: https://blackcloak.io/resources/
- group: company
  title: ''
  type: Blog
  url: https://blackcloak.io/cybersecurity-blog/
- group: operate
  title: ''
  type: Support
  url: https://blackcloak.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackcloak.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackcloak.io/terms-conditions/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.blackcloak.io/
- group: commercial
  href: https://artifacts.apis.io/blackcloak/terms/blackcloak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackcloak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackcloak/privacy/blackcloak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackcloak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackcloak/compliance/blackcloak-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blackcloak-compliance.yml
- group: other
  href: https://artifacts.apis.io/blackcloak/eligibility/blackcloak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackcloak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackcloak/ai-preferences/blackcloak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackcloak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackcloak/data-license/blackcloak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackcloak-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: Documentation pages return JavaScript challenges, preventing machine‑readable spec discovery.
  evidence:
  - status: 429
    url: https://blackcloak.io/resources/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-29'
description: BlackCloak provides digital executive protection and personal cybersecurity services, safeguarding high‑profile individuals and enterprises from deepfake scams, impersonation, and cyber threats. Their platform offers monitoring, threat detection, and response tools tailored for executives, families, and high‑net‑worth individuals, combining technology and expert guidance to mitigate personal and corporate risk.
image: https://blackcloak.io/wp-content/uploads/2026/09/NEW-VID-THUMBNAIL.jpg
layout: provider
modified: '2026-09-29'
name: Blackcloak
nav: Providers
network: true
overview: 'Blackcloak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Cybersecurity, Executive Protection, Personal Safety, and Digital Identity.


  Blackcloak''s developer surface includes documentation, engineering blog, support, and 20 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 25.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackcloak/blackcloak-2026-11-03T121831.png
security:
- kind: domain-security
  name: Blackcloak Domain Security
  slug: blackcloak-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blackcloak Vulnerability Disclosure
  slug: blackcloak-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Blackcloak Trust Center
  slug: blackcloak-trust-center
  summary_line: SOC 2
slug: blackcloak
tags:
- Security
- Cybersecurity
- Executive Protection
- Personal Safety
- Digital Identity
website: https://blackcloak.io
---
