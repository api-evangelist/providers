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
  title: ''
  type: Compliance
  url: https://www.govsignals.ai/security/
- group: agent
  href: https://artifacts.apis.io/govsignals/llms/govsignals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govsignals-llms.txt
- group: other
  href: https://artifacts.apis.io/govsignals/hosts/govsignals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govsignals-hosts.yml
- group: other
  href: https://artifacts.apis.io/govsignals/vendors/govsignals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govsignals-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.govsignals.ai/security/
- group: start
  title: ''
  type: Login
  url: https://www.govsignals.ai/sign-in/
- group: other
  title: ''
  type: Leadership
  url: https://www.govsignals.ai/team/derek-hoyt/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.app.govsignals.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GovSignals
- group: auth
  href: https://artifacts.apis.io/govsignals/security/govsignals-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/govsignals-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/govsignals/security/govsignals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govsignals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.govsignals.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.govsignals.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.govsignals.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.govsignals.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govsignals.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govsignals.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/govsignals/terms/govsignals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govsignals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/govsignals/privacy/govsignals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/govsignals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/govsignals/compliance/govsignals-compliance.yml
  title: ''
  type: Attestations
  url: compliance/govsignals-compliance.yml
- group: other
  href: https://artifacts.apis.io/govsignals/eligibility/govsignals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/govsignals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/govsignals/ai-preferences/govsignals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/govsignals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/govsignals/data-license/govsignals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/govsignals-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL or MCP spec could be retrieved; GraphQL endpoint returned 401 and OpenAPI URLs 404.
  evidence:
  - status: 401
    url: https://app.govsignals.ai/api/graphql
  - status: 404
    url: https://api.govsignals.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: GovSignals provides a next‑generation AI‑driven acquisition platform for U.S. government agencies and industry partners. Their solution automates market research, drafting, and award documentation, while managing consortia to secure contracts. The platform offers AI agents that generate documents, a marketplace for vendors, and tools for compliance and security, aiming to streamline the procurement lifecycle from request to award.
image: https://www.govsignals.ai/assets/social/govsignals-ai-acquisition-og.png
layout: provider
modified: '2026-10-29'
name: GovSignals
nav: Providers
network: true
overview: 'GovSignals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Procurement, Government, and Platform.


  GovSignals'' developer surface includes documentation, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: GovSignals Plans Pricing
  plan_count: 0
  slug: govsignals-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.3
      score: 19.5
      weight: 0.15
    base: 24.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govsignals/govsignals-2026-11-03T132952.png
security:
- kind: domain-security
  name: GovSignals Domain Security
  slug: govsignals-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: GovSignals Trust Center
  slug: govsignals-trust-center
  summary_line: SOC 2, FedRAMP
slug: govsignals
tags:
- Company
- Artificial Intelligence
- Procurement
- Government
- Platform
website: https://www.govsignals.ai/
---
