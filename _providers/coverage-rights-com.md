---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public, read-only Model Context Protocol server (Streamable HTTP, JSON-RPC) exposing Coverage Rights'' published insurance-denial data to AI assistants -- insurer CY2025 CMS-0057-F prior-authorization '
  name: Coverage Rights MCP Server
  slug: coverage-rights-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/coverage-rights-com/plans/coverage-rights-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coverage-rights-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coverage-rights-com/conventions/coverage-rights-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coverage-rights-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coverage-rights-com/authentication/coverage-rights-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coverage-rights-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coverage-rights-com/llms/coverage-rights-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coverage-rights-com-llms.txt
- group: other
  href: https://artifacts.apis.io/coverage-rights-com/hosts/coverage-rights-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coverage-rights-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coverage-rights-com/integrations/coverage-rights-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coverage-rights-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coverage-rights-com/vendors/coverage-rights-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coverage-rights-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coverage-rights-com/security/coverage-rights-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverage-rights-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coverage-rights.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.coverage-rights.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://www.coverage-rights.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverage-rights.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coverage-rights.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/coverage-rights-com/terms/coverage-rights-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverage-rights-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverage-rights-com/privacy/coverage-rights-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverage-rights-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/coverage-rights-com/ai-preferences/coverage-rights-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coverage-rights-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coverage-rights-com/data-license/coverage-rights-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coverage-rights-com-data-license.yml
created: '2026-11-04'
description: Coverage Rights (coverage-rights.com) is a patient-side research and self-help service for health insurance denials, built and operated by Growth Stack Technologies. It compiles insurer-published prior-authorization disclosures, published external-review decisions and primary appeal authorities into insurer denial and overturn rates, outcomes by treatment and condition, and appeal-rights guides (Medicare Advantage, Original Medicare, employer, marketplace, Medicaid). A free 'Explain my denial' tool maps the appeal route, an optional $9 one-time appeal-document package is sold, and a public, read-only MCP server at https://www.coverage-rights.com/api/mcp exposes the data to AI assistants.
image: https://www.coverage-rights.com/apple-icon.png
layout: provider
mcp_servers:
- description: ''
  name: Coverage Rights MCP Server
  slug: mcp
modified: '2026-11-04'
name: Coverage Rights
nav: Providers
network: true
overview: 'Coverage Rights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Insurance Denials, Appeals, and Prior Authorization.


  Coverage Rights'' developer surface includes authentication, documentation, support, and 14 more developer resources.'
plans:
- name: Coverage Rights Plans Pricing
  plan_count: 2
  slug: coverage-rights-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Coverage Rights Rate Limits
  slug: coverage-rights-com-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 16.6
      score: 13.7
      weight: 0.15
    base: 21.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coverage Rights Authentication
  slug: coverage-rights-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coverage Rights Domain Security
  slug: coverage-rights-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coverage-rights-com
tags:
- Company
- Health Insurance
- Insurance Denials
- Appeals
- Prior Authorization
- Healthcare Data
- Medicare
- MCP
website: https://www.coverage-rights.com/
---
