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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for VXT AI-powered call and meeting note automation platform
  name: VXT API
  slug: vxt-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vxt/plans/vxt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vxt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vxt/conformance/vxt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vxt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vxt/llms/vxt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vxt-llms.txt
- group: other
  href: https://artifacts.apis.io/vxt/hosts/vxt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vxt-hosts.yml
- group: other
  href: https://artifacts.apis.io/vxt/vendors/vxt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vxt-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.vxt.ai/integrations/webhooks
- group: company
  title: ''
  type: Newsroom
  url: https://www.vxt.ai/media
- group: other
  title: ''
  type: Leadership
  url: https://www.vxt.ai/products/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vxt.ai/changelog
- group: auth
  href: https://artifacts.apis.io/vxt/security/vxt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vxt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vxt.ai/
- group: operate
  title: ''
  type: Support
  url: https://support.vxt.co.nz/
- group: company
  title: ''
  type: Blog
  url: https://www.vxt.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vxt.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vxt.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vxt.ai/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/vxt/terms/vxt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vxt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vxt/privacy/vxt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vxt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vxt/eligibility/vxt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vxt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vxt/data-license/vxt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vxt-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Provider documentation at https://www.vxt.ai is HTML only and does not expose a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://www.vxt.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: VXT provides AI-powered call and meeting note automation for law firms, turning conversations into structured legal paperwork, call recordings, time tracking, and email drafts. Integrated with major legal software, it aims to recover extra billable minutes and streamline workflow for lawyers.
image: https://cdn.prod.website-files.com/610ddb83766d492e4422c09f/6a8bceb28505e9c8f0cf7465_OG%20image%20(1).jpg
layout: provider
modified: '2026-10-28'
name: VXT
nav: Providers
network: true
overview: 'VXT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Call Automation, and Software-as-a-Service.


  VXT''s developer surface includes changelog, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: VXT Plans Pricing
  plan_count: 3
  slug: vxt-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VXT Domain Security
  slug: vxt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vxt
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Call Automation
- Software-as-a-Service
website: https://www.vxt.ai/
---
