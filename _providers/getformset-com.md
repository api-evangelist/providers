---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for formset service as documented
  name: Formset API
  slug: formset-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getformset-com/plans/getformset-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getformset-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getformset-com/llms/getformset-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getformset-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getformset-com/well-known/getformset-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getformset-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getformset-com/hosts/getformset-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getformset-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getformset.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.getformset.com/templates/sign-up-sheet
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getformset.com/privacy
- group: auth
  href: https://artifacts.apis.io/getformset-com/security/getformset-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getformset-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getformset.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getformset.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getformset.com/pricing
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://www.getformset.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Formset is an AI‑powered form builder that lets you describe a form in natural language using Claude or ChatGPT. The service generates the form, hosts it, collects responses, and provides the answers back to you. It offers a free tier and a Pro plan at $12 USD per month, targeting developers and businesses looking to quickly create interactive forms without coding.
image: https://www.getformset.com/og-image.png
layout: provider
modified: '2026-11-09'
name: formset
nav: Providers
network: true
overview: 'formset is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Form Builder, ChatGPT, Claude, No‑code Forms, and Privacy.


  formset''s developer surface includes signup flow, documentation, pricing, and 8 more developer resources.'
plans:
- name: formset Plans Pricing
  plan_count: 2
  slug: getformset-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getformset-com/getformset-com-2026-12-08T212049.png
security:
- kind: domain-security
  name: formset Domain Security
  slug: getformset-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getformset-com
tags:
- Form Builder
- ChatGPT
- Claude
- No‑code Forms
- Privacy
website: https://www.getformset.com/
---
