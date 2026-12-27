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
api_count: 1
apis:
- description: Agentic AI banking platform API (no public machine‑readable contract discovered)
  name: Payman AI API
  slug: payman-ai-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://paymanai.com/security
- group: auth
  href: https://artifacts.apis.io/paymanai/security/paymanai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/paymanai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/paymanai/conformance/paymanai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymanai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paymanai/llms/paymanai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymanai-llms.txt
- group: other
  href: https://artifacts.apis.io/paymanai/hosts/paymanai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymanai-hosts.yml
- group: other
  href: https://artifacts.apis.io/paymanai/vendors/paymanai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paymanai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paymanai/security/paymanai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paymanai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paymanai/security/paymanai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paymanai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paymanai/security/paymanai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymanai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paymanai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paymanai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://paymanai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://paymanai.com/agentic-banking
- group: company
  title: ''
  type: Blog
  url: https://paymanai.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paymanai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymanai.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/paymanai/terms/paymanai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paymanai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paymanai/privacy/paymanai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paymanai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paymanai/compliance/paymanai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paymanai-compliance.yml
- group: other
  href: https://artifacts.apis.io/paymanai/eligibility/paymanai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paymanai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paymanai/ai-preferences/paymanai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paymanai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paymanai/data-license/paymanai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paymanai-data-license.yml
created: '2026-10-21'
description: Payman AI, Inc provides agentic AI solutions for banks and credit unions, enabling autonomous handling of payments, transfers, account analysis, and customer interactions through voice or text interfaces. Their platform integrates with existing banking systems while maintaining strict security and compliance, offering a trusted AI-driven banking experience under the control of financial institutions.
image: https://paymanai.com/images/og-image.png
layout: provider
modified: '2026-10-21'
name: Payman AI, Inc
nav: Providers
network: true
overview: 'Payman AI, Inc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Banking, Fintech, and AI Agents.


  Payman AI, Inc''s developer surface includes documentation, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.4
      score: 23.8
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paymanai/paymanai-2026-11-03T141023.png
security:
- kind: domain-security
  name: Payman AI, Inc Domain Security
  slug: paymanai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Payman AI, Inc Vulnerability Disclosure
  slug: paymanai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Payman AI, Inc Trust Center
  slug: paymanai-trust-center
  summary_line: SOC 2
slug: paymanai
tags:
- Company
- Artificial Intelligence
- Banking
- Fintech
- AI Agents
website: https://paymanai.com/
---
