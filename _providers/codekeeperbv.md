---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/codekeeperbv/plans/codekeeperbv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codekeeperbv-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/codekeeperbv/authentication/codekeeperbv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codekeeperbv-authentication.yml
- group: design
  href: https://artifacts.apis.io/codekeeperbv/conformance/codekeeperbv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codekeeperbv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codekeeperbv/llms/codekeeperbv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codekeeperbv-llms.txt
- group: other
  href: https://artifacts.apis.io/codekeeperbv/hosts/codekeeperbv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codekeeperbv-hosts.yml
- group: other
  href: https://artifacts.apis.io/codekeeperbv/vendors/codekeeperbv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codekeeperbv-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://codekeeper.co/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codekeeper.co/terms
- group: operate
  title: ''
  type: Support
  url: https://codekeeper.co/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codekeeper.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://codekeeper.co/pricing
- group: auth
  href: https://artifacts.apis.io/codekeeperbv/security/codekeeperbv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codekeeperbv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codekeeper.co
- group: commercial
  href: https://artifacts.apis.io/codekeeperbv/terms/codekeeperbv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codekeeperbv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codekeeperbv/privacy/codekeeperbv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codekeeperbv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codekeeperbv/compliance/codekeeperbv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codekeeperbv-compliance.yml
- group: other
  href: https://artifacts.apis.io/codekeeperbv/eligibility/codekeeperbv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codekeeperbv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codekeeperbv/ai-preferences/codekeeperbv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codekeeperbv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codekeeperbv/data-license/codekeeperbv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codekeeperbv-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible documentation pages.
  evidence:
  - status: 200
    url: https://codekeeper.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Codekeeper BV provides software escrow and continuity solutions, helping organizations protect source code, SaaS applications, and AI models. Their platform offers vendor risk and compliance services for regulations like DORA, NIS2, and CRA, alongside secure storage, backup, and verification tools.
layout: provider
modified: '2026-10-09'
name: Codekeeperbv
nav: Providers
network: true
overview: 'Codekeeperbv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software Escrow, Continuity, Software-as-a-Service, Backup, and Artificial Intelligence.


  Codekeeperbv''s developer surface includes authentication, support, pricing, and 16 more developer resources.'
plans:
- name: Codekeeperbv Plans Pricing
  plan_count: 6
  slug: codekeeperbv-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 25.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 27.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codekeeperbv/codekeeperbv-2026-11-03T124724.png
security:
- kind: authentication
  name: Codekeeperbv Authentication
  slug: codekeeperbv-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Codekeeperbv Domain Security
  slug: codekeeperbv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: codekeeperbv
tags:
- Software Escrow
- Continuity
- Software-as-a-Service
- Backup
- Artificial Intelligence
- Compliance
- Vendor Risk
website: https://codekeeper.co
---
