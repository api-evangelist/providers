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
  href: https://artifacts.apis.io/klaimee/plans/klaimee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klaimee-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/klaimee/hosts/klaimee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klaimee-hosts.yml
- group: build
  href: https://artifacts.apis.io/klaimee/integrations/klaimee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/klaimee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/klaimee/vendors/klaimee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klaimee-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Klaimee
- group: auth
  href: https://artifacts.apis.io/klaimee/security/klaimee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klaimee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klaimee.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.klaimee.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.klaimee.ai/apply
- group: operate
  title: ''
  type: Support
  url: mailto:contact@klaimee.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klaimee
- group: company
  title: ''
  type: Twitter
  url: https://x.com/klaimee_ai
- group: other
  title: Y Combinator company profile
  type: Profile
  url: https://www.ycombinator.com/companies/klaimee
- group: agent
  href: https://artifacts.apis.io/klaimee/llms/klaimee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klaimee-llms.txt
- group: agent
  href: https://artifacts.apis.io/klaimee/well-known/klaimee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klaimee-well-known.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klaimee.ai/#pricing
coverage:
  checked: '2026-11-07'
  detail: klaimee.ai is an insurance quote site whose own llms.txt and sitemap list only marketing, blog and application pages; /docs, /api, /developers and /openapi.json return 404 and api./docs. hosts do not resolve.
  evidence:
  - status: 200
    url: https://www.klaimee.ai/llms.txt
  - status: 404
    url: https://www.klaimee.ai/docs
  - status: 404
    url: https://www.klaimee.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Klaimee is a Y Combinator (Spring/P26 batch) startup building certification, financial guarantee, and liability insurance for AI agents running in production. The company evaluates an autonomous agent across risk dimensions such as scope, data exfiltration, unauthorized action, output integrity, adversarial manipulation, behavioral stability, model drift, and operational control, then issues a letter-graded certification report with remediation guidance and a Klaimee-Verified badge that AI vendors use to clear enterprise procurement. Certified agents are backed by a financial guarantee and by AI liability insurance priced against the certification score, covering the gap that traditional errors-and-omissions and cyber policies explicitly exclude — hallucinated outputs, unauthorized actions, data exposure, prompt injection, and wrongful commitments. Klaimee also runs a public adversarial-testing playground where teams can stress-test an agent with probes for prompt injection,
  jailbreak, decision drift, data leakage, and biased outputs. Klaimee currently sells a human-delivered certification and underwriting service; it publishes no public API, SDK, or developer documentation as of this enrichment pass. Founded in 2026 by Ines Boutemadja (CEO) and Julien Catonnet (CTO), based in San Francisco.
image: https://www.klaimee.ai/og-image.png
layout: provider
modified: '2026-11-07'
name: Klaimee
nav: Providers
network: true
overview: 'Klaimee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Artificial Intelligence, AI Agents, and Risk Management.


  Klaimee''s developer surface includes engineering blog, signup flow, support, pricing, and 12 more developer resources.'
plans:
- name: Klaimee Plans Pricing
  plan_count: 4
  slug: klaimee-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 16.6
      score: 1.9
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klaimee/klaimee-2026-07-25T223925.png
security:
- kind: domain-security
  name: Klaimee Domain Security
  slug: klaimee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klaimee
tags:
- Company
- Insurance
- Artificial Intelligence
- AI Agents
- Risk Management
- Certification
- Governance
- Compliance
- Insurtech
- Y Combinator
website: https://www.klaimee.ai/
---
