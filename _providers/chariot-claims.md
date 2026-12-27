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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chariot-claims/security/chariot-claims-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chariot-claims-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chariot-claims/well-known/chariot-claims-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chariot-claims-security.txt
- group: auth
  href: https://artifacts.apis.io/chariot-claims/well-known/chariot-claims-chariotclaims-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chariot-claims-chariotclaims-security.txt
- group: auth
  href: https://artifacts.apis.io/chariot-claims/well-known/chariot-claims-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chariot-claims-app-security.txt
- group: agent
  href: https://artifacts.apis.io/chariot-claims/well-known/chariot-claims-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chariot-claims-well-known.yml
- group: other
  href: https://artifacts.apis.io/chariot-claims/hosts/chariot-claims-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chariot-claims-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chariotclaims.com/terms
- group: auth
  href: https://artifacts.apis.io/chariot-claims/security/chariot-claims-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chariot-claims-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chariot-claims/security/chariot-claims-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chariot-claims-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chariotclaims.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chariotclaims.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.chariotclaims.com/sign-in
- group: commercial
  href: https://artifacts.apis.io/chariot-claims/terms/chariot-claims-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chariot-claims-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chariot-claims/privacy/chariot-claims-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chariot-claims-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chariot-claims/eligibility/chariot-claims-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chariot-claims-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chariot-claims/ai-preferences/chariot-claims-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chariot-claims-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chariot-claims/data-license/chariot-claims-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chariot-claims-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: No public developer program or API documentation is offered; attempts to fetch OpenAPI spec at https://api.chariotclaims.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.chariotclaims.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Chariot Claims provides a platform that helps consumers discover, file, and receive compensation for claims against corporations. It connects users with vetted law firms, offers a no‑upfront‑cost model, and aims to make justice accessible through a simple online process.
image: https://framerusercontent.com/assets/xzu1WKxjBkOLCiSnhgQslpLTcno.png
layout: provider
modified: '2026-10-08'
name: Chariot Claims
nav: Providers
network: true
overview: 'Chariot Claims is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Legal Tech, Claims, and Consumer Protection.


  Chariot Claims'' developer surface includes signup flow and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 15.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chariot-claims/chariot-claims-2026-11-03T123905.png
security:
- kind: domain-security
  name: Chariot Claims Domain Security
  slug: chariot-claims-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chariot Claims Vulnerability Disclosure
  slug: chariot-claims-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chariot-claims
tags:
- Company
- Insurance
- Legal Tech
- Claims
- Consumer Protection
website: https://www.chariotclaims.com/
---
