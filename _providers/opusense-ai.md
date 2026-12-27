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
  href: https://artifacts.apis.io/opusense-ai/plans/opusense-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opusense-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.opusense.com/en
- group: auth
  href: https://artifacts.apis.io/opusense-ai/security/opusense-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opusense-ai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/opusense-ai/llms/opusense-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opusense-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/opusense-ai/hosts/opusense-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opusense-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/opusense-ai/integrations/opusense-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opusense-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opusense-ai/vendors/opusense-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opusense-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opusense-ai/security/opusense-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opusense-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opusense.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opusense.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.opusense.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.opusense.com/blog/feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opusense.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opusense.com/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://compliance.opusense.com/en/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://compliance.opusense.com/en/requests
coverage:
  checked: '2026-12-23'
  detail: 'Opusense sells a web and mobile field-inspection product with no developer docs, API reference or published contract: www.opusense.com/docs is 404, its llms.txt and sitemap list only product, pricing, blog and legal pages, robots.txt disallows /api/, and api.opusense.com answers 403 "Missing Authentication Token" at its root with nothing documenting it.'
  evidence:
  - status: 200
    url: https://www.opusense.com/llms.txt
  - status: 404
    url: https://www.opusense.com/docs
  - status: 200
    url: https://www.opusense.com/sitemap.xml
  - status: 403
    url: https://api.opusense.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Opusense (Opusense AI Inc., Toronto, Canada; backed by Y Combinator) builds AI-native field inspection and reporting software for construction teams, engineers and architects, and property and facility managers. Field teams capture photos and voice notes on site, including offline, and Opusense generates branded inspection reports and daily progress reports in a firm's own template, with reviewer sign-off, revision history and .docx export, and turns findings into tracked crew tasks and work orders. It runs on the web, iOS and Android, claims sync with Fieldwire and Procore, and is SOC 2 Type II certified. Opusense publishes no public developer API or API documentation; accounts are set up with the team after a demo.
image: https://www.opusense.com/opengraph-image
layout: provider
modified: '2026-12-23'
name: Opusense
nav: Providers
network: true
overview: 'Opusense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Field Inspection, Reporting, and Artificial Intelligence.


  Opusense''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Opusense Plans Pricing
  plan_count: 4
  slug: opusense-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Opusense Rate Limits
  slug: opusense-ai-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opusense Domain Security
  slug: opusense-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opusense Trust Center
  slug: opusense-ai-trust-center
  summary_line: SOC 2 Type II
slug: opusense-ai
tags:
- Company
- Construction
- Field Inspection
- Reporting
- Artificial Intelligence
- Property Management
- Mobile
website: https://www.opusense.com/
---
