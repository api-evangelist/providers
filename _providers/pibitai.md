---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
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
  title: ''
  type: Pricing
  url: https://pibit.ai/features/pricing-scenarios
- group: design
  href: https://artifacts.apis.io/pibitai/conformance/pibitai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pibitai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pibitai/llms/pibitai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pibitai-llms.txt
- group: other
  href: https://artifacts.apis.io/pibitai/hosts/pibitai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pibitai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pibitai/integrations/pibitai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pibitai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pibitai/vendors/pibitai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pibitai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pibitai/packages/pibitai-packages.yml
  title: ''
  type: SDKs
  url: packages/pibitai-packages.yml
- group: build
  href: https://artifacts.apis.io/pibitai/packages/pibitai-packages.yml
  title: ''
  type: Packages
  url: packages/pibitai-packages.yml
- group: auth
  href: https://artifacts.apis.io/pibitai/security/pibitai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pibitai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pibit.ai
- group: docs
  title: ''
  type: Documentation
  url: https://pibit.ai/guides-hub
- group: company
  title: ''
  type: Blog
  url: https://pibit.ai/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://pibit.ai/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pibit-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pibit.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pibit.ai/terms-page
- group: build
  title: ''
  type: Integrations
  url: https://pibit.ai/integrations
- group: start
  title: ''
  type: SignUp
  url: https://pibit.ai/request-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pibitai/
- group: other
  title: ''
  type: X
  url: https://x.com/pibit_ai
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pibit.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pibit.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://pibit.ai/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Pibit AI sells its AI Underwriting OS through a demo request; its site and llms.txt publish no API reference, contract or developer portal, and the only machine surface seen (api.pibit.ai/mcp) answers 403 to anonymous requests.
  evidence:
  - status: 200
    url: https://pibit.ai/llms.txt
  - status: 200
    url: https://pibit.ai/request-a-demo
  - status: 403
    url: https://api.pibit.ai/mcp
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: 'Pibit AI (Pibit.ai, Inc., South San Francisco) builds the AI Underwriting OS for commercial, specialty and E&S insurance: AI agents that take carrier and MGA submissions through intake and clearance, document extraction and research, triage and risk analysis, rating and pricing, quote and bind, and portfolio management, with a human-in-the-loop verified mode. It is a Guidewire Technology partner building a PolicyCenter integration, and publishes no public developer API.'
image: https://cdn.prod.website-files.com/690b3316f357155705562e68/6aca274aaca7079066e8bea4_og-home-v2.png
layout: provider
modified: '2026-12-23'
name: Pibit AI
nav: Providers
network: true
overview: 'Pibit AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Underwriting, Artificial Intelligence, and Insurtech.


  Pibit AI''s developer surface includes pricing, documentation, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: Pibit AI Plans Pricing
  plan_count: 0
  slug: pibitai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Pibit AI Rate Limits
  slug: pibitai-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 16.6
      score: 22.3
      weight: 0.15
    base: 17.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pibit AI Domain Security
  slug: pibitai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pibitai
tags:
- Company
- Insurance
- Underwriting
- Artificial Intelligence
- Insurtech
- Commercial Insurance
- Document Extraction
website: https://pibit.ai
---
