---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PAYJN Agentic Access
  operation_count: 8
  slug: payjn-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL_template: https://{your-api-host}
  baseurl_source: spec_template
  description: The Account API from PAYJN, for account.
  name: PAYJN Account API
  slug: payjn-com-account-api
- baseURL_template: https://{your-api-host}
  baseurl_source: spec_template
  description: The Collections API from PAYJN, for collections.
  name: PAYJN Collections API
  slug: payjn-com-collections-api
- baseURL_template: https://{your-api-host}
  baseurl_source: spec_template
  description: The Payouts API from PAYJN, for payouts.
  name: PAYJN Payouts API
  slug: payjn-com-payouts-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/payjn-com/capabilities/payjn-com-capability-edges.yml
  title: PAYJN Business Capability Map
  type: CapabilityMap
  url: capabilities/payjn-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payjn-com/agentic-access/payjn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payjn-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/payjn-com/rules/payjn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/payjn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/payjn-com/vocabulary/payjn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payjn-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payjn-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/payjn-com/changelog/payjn-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payjn-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/payjn-com/authentication/payjn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payjn-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/payjn-com/conformance/payjn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payjn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payjn-com/llms/payjn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payjn-com-llms.txt
- group: other
  href: https://artifacts.apis.io/payjn-com/hosts/payjn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payjn-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payjn.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.payjn.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payjn.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.payjn.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.payjn.com/changelog/
- group: auth
  href: https://artifacts.apis.io/payjn-com/security/payjn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payjn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payjn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payjn.com/
created: '2026-12-02'
description: PAYJN provides a single API that enables local payment collections and payouts across several Asian markets, including Indonesia, Pakistan, Bangladesh, Vietnam, India, and Malaysia. The service supports various local payment methods such as QRIS, BCA, BNI, and mobile wallets like OVO and DANA. Merchants can integrate the API to handle pay‑ins and payouts with consistent signing and notification mechanisms, while there are no setup or monthly fees; pricing is agreed after a short merchant review, based on payment method and expected volume. PAYJN emphasizes secure communications, transparent reporting, and dedicated support for international businesses seeking local payment solutions in Asia.
image: https://www.payjn.com/assets/logo.png
layout: provider
modified: '2026-12-02'
name: PAYJN
nav: Providers
network: true
overview: 'PAYJN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Collections API, and Payouts API. Tagged areas include Company, Payments, Asia, and Fintech.


  The PAYJN catalog on APIs.io includes 1 Spectral governance ruleset.


  PAYJN''s developer surface includes changelog, authentication, support, documentation, and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: PAYJN API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: payjn-com-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.11
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 41.2
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PAYJN Authentication
  slug: payjn-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PAYJN Domain Security
  slug: payjn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-balance
  slug: payjn-com-get-balance
  url: https://artifacts.apis.io/payjn-com/skills/payjn-com-get-balance.md
slug: payjn-com
tags:
- Company
- Payments
- Asia
- Fintech
website: https://www.payjn.com/
---
