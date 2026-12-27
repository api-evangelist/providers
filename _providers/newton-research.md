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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.newtonresearch.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.newtonresearch.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.newtonresearch.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newtonresearch.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/newton-research/security/newton-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newton-research-domain-security.yml
- group: design
  href: https://artifacts.apis.io/newton-research/conformance/newton-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newton-research-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.newtonresearch.ai/
- group: agent
  href: https://artifacts.apis.io/newton-research/llms/newton-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newton-research-llms.txt
- group: commercial
  href: https://artifacts.apis.io/newton-research/plans/newton-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newton-research-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/newton-research/privacy/newton-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newton-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newton-research/compliance/newton-research-compliance.yml
  title: ''
  type: Attestations
  url: compliance/newton-research-compliance.yml
coverage:
  checked: '2026-08-12'
  detail: Newton Research claims in its CEO's own AdCP letter to leverage MCP and A2A "today", but serves no endpoint for either — all 18 /.well-known/ probes across both company hosts 404, no api/docs/developer/mcp subdomain resolves, and the only route to the platform is the "someone from our team will follow-up" contact form.
  evidence:
  - status: 404
    url: https://www.newtonresearch.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.newtonresearch.ai/.well-known/adagents.json
  - status: 404
    url: https://www.newtonresearch.ai/mcp
  - status: 404
    url: https://www.newtonresearch.ai/pricing
  - status: 200
    url: https://www.newtonresearch.ai/contact
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Newton Research builds a team of specially trained AI agents for marketing analytics. Pre-built or custom agents connect to a customer's existing data infrastructure, write and execute code, and automate analytics workflows — data exploration and preparation, audience management, Customer 360, planning and activation, cross-channel measurement and attribution, anomaly detection, yield management, and automated reporting — with data remaining on the customer's own instance. Founded by John Hoctor, Matthew Emans, and Steven Bennett, the company is backed by Bessemer Venture Partners and is a member of the NVIDIA Inception program. Newton states SOC 2, GDPR, and CCPA compliance. No public developer API surface is published as of this profile.
image: https://cdn.prod.website-files.com/675abf0afaec64b833d93565/67783b3d62f5533326aa208d_newton%20OG.png
layout: provider
modified: '2026-08-12'
name: Newton Research
nav: Providers
network: true
overview: 'Newton Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing Analytics, MarTech, and AdTech.


  Newton Research''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Newton Research Plans Pricing
  plan_count: 0
  slug: newton-research-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newton-research/newton-research-2026-08-07T185140.png
security:
- kind: domain-security
  name: Newton Research Domain Security
  slug: newton-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newton-research
tags:
- Company
- Artificial Intelligence
- Marketing Analytics
- MarTech
- AdTech
- AI Agents
- Data Science
- Analytics
website: https://www.newtonresearch.ai/
---
