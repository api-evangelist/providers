---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/astelia/llms/astelia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astelia-llms.txt
- group: agent
  href: https://artifacts.apis.io/astelia/well-known/astelia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astelia-well-known.yml
- group: other
  href: https://artifacts.apis.io/astelia/hosts/astelia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astelia-hosts.yml
- group: build
  href: https://artifacts.apis.io/astelia/integrations/astelia-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/astelia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/astelia/vendors/astelia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astelia-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.astelia.io/newsroom
- group: auth
  href: https://artifacts.apis.io/astelia/security/astelia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astelia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/astelia/security/astelia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astelia-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.astelia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.astelia.io
- group: company
  title: ''
  type: Blog
  url: https://www.astelia.io/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astelia.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astelia.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.astelia.io/get-a-demo
- group: start
  title: ''
  type: Login
  url: https://accounts.astelia.io/sign-in
- group: company
  title: ''
  type: Website
  url: https://astelia.io
- group: commercial
  href: https://artifacts.apis.io/astelia/terms/astelia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astelia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astelia/privacy/astelia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astelia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astelia/eligibility/astelia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astelia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astelia/ai-preferences/astelia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astelia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/astelia/data-license/astelia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astelia-data-license.yml
created: '2026-07-17'
description: Astelia is an AI-native exposure management and vulnerability management company whose platform helps security teams find and fix the reachable fraction of their vulnerabilities. Using agentic AI and read-only integrations, Astelia maps network topology, extracts the technical requirements an exploit actually needs, and correlates reachability with network context to surface which vulnerabilities are truly exploitable by an attacker. Rather than ranking issues on probability scores alone, it delivers attack-path visualization, coverage-gap analysis, and evidence-based remediation guidance tailored to each organization's environment. Astelia is backed by Index Ventures and documents its security posture in a public trust center (SOC 2 Type 2, ISO/IEC 27001:2022, HIPAA, GDPR). This API Evangelist profile enriches the company as a network lead; the product surface is enterprise SaaS with no public API published at this time.
image: https://cdn.prod.website-files.com/6980860748ed9e85e8888e80/698c90c94ff0fcf0db83377d_Exposure%20Management%20-%20Share%20image.png
layout: provider
modified: '2026-07-18'
name: Astelia
nav: Providers
network: true
overview: 'Astelia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Vulnerability Management, Exposure Management, and Attack Surface Management.


  Astelia''s developer surface includes documentation, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astelia/astelia-2026-07-25T201449.png
security:
- kind: domain-security
  name: Astelia Domain Security
  slug: astelia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Astelia Trust Center
  slug: astelia-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: astelia
tags:
- Company
- Security
- Vulnerability Management
- Exposure Management
- Attack Surface Management
- Cybersecurity
- Artificial Intelligence
- AI Agents
website: https://astelia.io
---
