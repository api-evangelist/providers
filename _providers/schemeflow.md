---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/schemeflow/plans/schemeflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schemeflow-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.schemeflow.com/
- group: auth
  href: https://artifacts.apis.io/schemeflow/security/schemeflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/schemeflow-trust-center.yml
- group: design
  href: https://artifacts.apis.io/schemeflow/conformance/schemeflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schemeflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schemeflow/llms/schemeflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schemeflow-llms.txt
- group: other
  href: https://artifacts.apis.io/schemeflow/hosts/schemeflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/schemeflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/schemeflow/integrations/schemeflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/schemeflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/schemeflow/vendors/schemeflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/schemeflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/schemeflow/security/schemeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schemeflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.schemeflow.com
- group: operate
  title: ''
  type: Support
  url: https://support.schemeflow.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.schemeflow.com/getting-started/quick-start-guide
- group: company
  title: ''
  type: Blog
  url: https://www.schemeflow.com/insights
- group: start
  title: ''
  type: Login
  url: https://us.app.schemeflow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.schemeflow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schemeflow.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schemeflow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/schemeflow
- group: other
  title: ''
  type: Subprocessors
  url: https://www.schemeflow.com/sub-processors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.schemeflow.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.schemeflow.com/security
coverage:
  checked: '2026-12-23'
  detail: SchemeFlow sells an AI report-drafting web app and Word add-in; its llms.txt, technology and security pages and Helpkit help centre document no API, and no OpenAPI, GraphQL, MCP or agent card answered on www, app, support, trust or api.schemeflow.com.
  evidence:
  - status: 200
    url: https://www.schemeflow.com/llms.txt
  - status: 200
    url: https://www.schemeflow.com/technology
  - status: 200
    url: https://support.schemeflow.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SchemeFlow (SchemeFlow US Inc., part of the SFT Group) builds specialized AI software for engineers and environmental professionals. Its platform drafts technical reports such as Phase I Environmental Site Assessments and traffic studies in a firm's own template, ingesting source data like environmental records, GIS layers and prior reports, and adds AI review, an AI agent builder, a knowledge base and GIS map automation, delivered through a web app and a Microsoft Word add-in. SchemeFlow publishes no public developer API.
image: https://www.schemeflow.com/assets/schemeflow-logo-C4c0TF5h.svg
layout: provider
modified: '2026-12-23'
name: SchemeFlow
nav: Providers
network: true
overview: 'SchemeFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Environmental, and Report Generation.


  SchemeFlow''s developer surface includes support, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: SchemeFlow Plans Pricing
  plan_count: 1
  slug: schemeflow-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: SchemeFlow Rate Limits
  slug: schemeflow-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SchemeFlow Domain Security
  slug: schemeflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SchemeFlow Trust Center
  slug: schemeflow-trust-center
  summary_line: SOC 2 Type 2
slug: schemeflow
tags:
- Company
- Artificial Intelligence
- Engineering
- Environmental
- Report Generation
- GIS
- Y Combinator
website: https://www.schemeflow.com
---
