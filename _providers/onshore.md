---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- group: commercial
  href: https://artifacts.apis.io/onshore/plans/onshore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onshore-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onshore/conformance/onshore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onshore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onshore/llms/onshore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onshore-llms.txt
- group: other
  href: https://artifacts.apis.io/onshore/hosts/onshore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onshore-hosts.yml
- group: build
  href: https://artifacts.apis.io/onshore/integrations/onshore-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onshore-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onshore/vendors/onshore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onshore-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onshore/security/onshore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onshore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onshore.com/
- group: company
  title: ''
  type: Blog
  url: https://onshore.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onshore.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onshore.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://onshore.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://onshore.com/
coverage:
  checked: '2026-12-23'
  detail: Onshore sells R&D tax credit, 179D and cost segregation studies as a managed service; its site, sitemap and llms.txt name no API, SDK, webhooks or developer docs, and app.onshore.com and portal.onshore.com are customer-login JavaScript shells, not developer surfaces.
  evidence:
  - status: 200
    url: https://onshore.com/
  - status: 200
    url: https://onshore.com/llms.txt
  - status: 200
    url: https://portal.onshore.com/
  - status: 404
    url: https://onshore.com/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Onshore, Inc. is a U.S. tax credits and incentives firm that pairs AI agents with credentialed tax professionals to find, document, and defend R&D tax credits, the 179D energy-efficient commercial building deduction, and cost segregation studies for agriculture, architecture and engineering, manufacturing, and oil and gas businesses. Customers connect existing systems or upload documents, and every filing is reviewed by a tax expert and delivered as an audit-ready packet. Onshore publishes no public API or developer program.
image: https://onshore.com/opengraph-image?6a3fcdcf3beced59
layout: provider
modified: '2026-12-23'
name: Onshore
nav: Providers
network: true
overview: 'Onshore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax Credits, R&D Tax Credit, Accounting, and Professional Services.


  Onshore''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Onshore Plans Pricing
  plan_count: 2
  slug: onshore-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onshore Domain Security
  slug: onshore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onshore
tags:
- Company
- Tax Credits
- R&D Tax Credit
- Accounting
- Professional Services
- Artificial Intelligence
- Cost Segregation
website: https://onshore.com/
---
