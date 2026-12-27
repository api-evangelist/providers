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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualitate.io/compliance
- group: auth
  href: https://artifacts.apis.io/qualitate/security/qualitate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualitate-trust-center.yml
- group: design
  href: https://artifacts.apis.io/qualitate/conformance/qualitate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qualitate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qualitate/llms/qualitate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualitate-llms.txt
- group: other
  href: https://artifacts.apis.io/qualitate/hosts/qualitate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qualitate-hosts.yml
- group: other
  href: https://artifacts.apis.io/qualitate/vendors/qualitate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qualitate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qualitate/security/qualitate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualitate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualitate.io/
- group: company
  title: ''
  type: Blog
  url: https://www.qualitate.io/news
- group: other
  title: ''
  type: Leadership
  url: https://www.qualitate.io/about
- group: operate
  title: ''
  type: Support
  url: https://www.qualitate.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualitate.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qualitate.io/terms-and-conditions
- group: build
  title: ''
  type: Integrations
  url: https://www.qualitate.io/platform/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualitate-io
- group: company
  title: ''
  type: Twitter
  url: https://x.com/qualitateio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.qualitate.io/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.qualitate.io/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Qualitate's integrations page offers an API, MCP and data feeds but publishes no reference or docs and routes every visitor to Book a Demo, while the MCP endpoint observed at app.qualitate.io/api/mcp answers 401.
  evidence:
  - status: 200
    url: https://www.qualitate.io/platform/integrations
  - status: 200
    url: https://www.qualitate.io/book-a-demo
  - status: 401
    url: https://app.qualitate.io/api/mcp
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Qualitate (Qualitate, Inc., New York) is a primary research platform that combines expert conversations with AI research tools. Investment firms and corporations use its Research Agent, Transcript Library and Company & Market Signals to search expert interview transcripts, launch AI-moderated or human-led custom interviews, and track buyer spending, adoption, churn and sentiment across companies and markets. Qualitate says customers can connect it to their own tools via an API, MCP and data feeds, but publishes no public developer documentation; access is arranged through a demo request. Backed by Insight Partners.
image: https://cdn.sanity.io/images/elrl7o4h/production/47cd0c629d7ee619de75929831d8c38051273dce-1200x630.png?q=90&w=1200&h=630&fit=crop&fm=jpg
layout: provider
modified: '2026-12-23'
name: Qualitate
nav: Providers
network: true
overview: 'Qualitate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Primary Research, Expert Networks, Market Intelligence, and Investment Research.


  Qualitate''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Qualitate Plans Pricing
  plan_count: 0
  slug: qualitate-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Qualitate Rate Limits
  slug: qualitate-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 15.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qualitate Domain Security
  slug: qualitate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qualitate Trust Center
  slug: qualitate-trust-center
  summary_line: SOC 2 Type II
slug: qualitate
tags:
- Company
- Primary Research
- Expert Networks
- Market Intelligence
- Investment Research
- Artificial Intelligence
- MCP
website: https://www.qualitate.io/
---
