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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/certa/security/certa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/certa-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.certa.ai/
- group: auth
  href: https://artifacts.apis.io/certa/security/certa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/certa/security/certa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certa/security/certa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/certa-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/certa/llms/certa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.certa.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.certa.ai/blogs/third-party-risk-management-transforming-risk-with-ai-powered-solutions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certa.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certa.ai/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.certa.ai/blog
- group: commercial
  href: https://artifacts.apis.io/certa/terms/certa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certa/privacy/certa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certa/eligibility/certa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/certa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/certa/data-license/certa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/certa-data-license.yml
created: '2026-07-17'
description: Certa (operated by Opinr, Inc. d/b/a Certa) is an AI-native third-party risk management (TPRM) and compliance platform that unifies the full third-party lifecycle — onboarding, due diligence, contract management, continuous compliance monitoring, and offboarding — in a single no-code system. Founded by Jag Lamba and headquartered in Saratoga, CA, Certa serves Fortune 500 companies (Honeywell, Uber, Mars, Box, Quantcast) across 120+ countries and 17 languages. The platform covers all risk domains — operational and resilience, infosec and cyber, compliance and legal, financial and credit, reputational, geopolitical, and ESG and ethical risk — via its Studio no-code process designer, Certa Connect (130+ native integrations), and embedded AI agents. Certa was named a Leader in the inaugural 2026 Gartner Magic Quadrant for Third-Party Risk Management Tools. External integration is available through an enterprise external API surfaced from the platform; no public OpenAPI or developer
  portal is published as of this profile.
image: https://cdn.prod.website-files.com/6820bfdc9a298d11ce76fdd3/68dea4c2fc5c5f9163323e9e_Certa.ai.jpg
layout: provider
modified: '2026-07-18'
name: Certa
nav: Providers
network: true
overview: 'Certa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Third-Party Risk Management, Compliance, Procurement, and Vendor Management.


  Certa''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 9.5
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certa/certa-2026-07-25T205008.png
security:
- kind: domain-security
  name: Certa Domain Security
  slug: certa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Certa Vulnerability Disclosure
  slug: certa-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Certa Trust Center
  slug: certa-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001:2022, GDPR
slug: certa
tags:
- Company
- Third-Party Risk Management
- Compliance
- Procurement
- Vendor Management
- Risk Management
- ESG
- KYC
- Supplier Onboarding
- Identity
- Verification
- Fraud Prevention
website: https://www.certa.ai/
---
