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
- group: design
  href: https://artifacts.apis.io/syntra/conformance/syntra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syntra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/syntra/llms/syntra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntra-llms.txt
- group: other
  href: https://artifacts.apis.io/syntra/hosts/syntra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/syntra-hosts.yml
- group: build
  href: https://artifacts.apis.io/syntra/integrations/syntra-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/syntra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/syntra/vendors/syntra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/syntra-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syntra/security/syntra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syntra.com
- group: company
  title: ''
  type: Blog
  url: https://www.syntra.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syntra.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syntra.com/terms
- group: start
  title: ''
  type: Login
  url: https://rcm.syntra.com
- group: operate
  title: ''
  type: FAQ
  url: https://www.syntra.com/faq
- group: build
  title: ''
  type: Integrations
  url: https://www.syntra.com/integrations
- group: company
  title: ''
  type: Careers
  url: https://www.workatastartup.com/companies/syntra
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.syntra.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Syntra sells a managed pre-bill chart and claim review service to medical practices; its site and llms.txt describe no API, developer docs or spec, /docs returns 404, api.syntra.com does not resolve, and rcm.syntra.com is a login-only customer dashboard.
  evidence:
  - status: 200
    url: https://www.syntra.com/llms.txt
  - status: 404
    url: https://www.syntra.com/docs
  - status: 200
    url: https://rcm.syntra.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Syntra (Lightning Medical Corp., DBA Syntra) is a Y Combinator-backed healthcare revenue-cycle company whose agentic software reviews medical charts and claims before they are submitted, then submits eligible encounters with humans in the loop. It works as an AI claim and chart scrubber on top of a practice's existing EHR and practice-management stack (Epic, Cerner, NextGen, athenahealth, eClinicalWorks, ModMed and others), and states it is HIPAA compliant and SOC 2 Type II certified. Syntra publishes no public API, developer portal or documentation; its customer dashboard at rcm.syntra.com requires a login.
image: https://www.syntra.com/syntra-logo.png
layout: provider
modified: '2026-12-24'
name: Syntra
nav: Providers
network: true
overview: 'Syntra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Billing, and Claims.


  Syntra''s developer surface includes engineering blog, FAQ, and 13 more developer resources.'
plans:
- name: Syntra Plans Pricing
  plan_count: 0
  slug: syntra-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Syntra Rate Limits
  slug: syntra-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 12.1
      score: 12.8
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syntra Domain Security
  slug: syntra-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syntra
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Claims
- Artificial Intelligence
- Y Combinator
website: https://www.syntra.com
---
