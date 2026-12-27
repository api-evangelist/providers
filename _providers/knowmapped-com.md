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
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/knowmapped-com/plans/knowmapped-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knowmapped-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/knowmapped-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/knowmapped-com/llms/knowmapped-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowmapped-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/knowmapped-com/well-known/knowmapped-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowmapped-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowmapped-com/hosts/knowmapped-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowmapped-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowmapped-com/vendors/knowmapped-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowmapped-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.knowmapped.com/register
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/educationfutures/publii-knowmapped-plugin/releases
- group: auth
  href: https://artifacts.apis.io/knowmapped-com/security/knowmapped-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowmapped-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowmapped.com/
- group: docs
  title: ''
  type: Documentation
  url: https://knowmapped.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://knowmapped.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://knowmapped.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowmapped.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowmapped.com/privacy
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite public documentation pages.
  evidence:
  - status: 307
    url: https://knowmapped.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KnowMapped, operated by Education Futures LLC, provides a knowledge‑mapping platform that connects ideas, evidence, and concepts through visual maps and futures wheels. The service lets users create, edit, and share interactive knowledge maps, supports AI‑assisted suggestions, and offers export options in JSON, Markdown, GraphML, and more. It targets researchers, educators, planners, and writers needing to organize complex information, with free and professional tiers offering generation credits and advanced collaboration features.
image: https://knowmapped.com/images/social-card.png
layout: provider
modified: '2026-11-13'
name: KnowMapped
nav: Providers
network: true
overview: 'KnowMapped is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Mapping, Artificial Intelligence, Education, and Collaboration.


  KnowMapped''s developer surface includes signup flow, changelog, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: KnowMapped Plans Pricing
  plan_count: 2
  slug: knowmapped-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowmapped-com/knowmapped-com-2026-12-08T223140.png
security:
- kind: domain-security
  name: KnowMapped Domain Security
  slug: knowmapped-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knowmapped-com
tags:
- Company
- Knowledge Mapping
- Artificial Intelligence
- Education
- Collaboration
- Visualization
website: https://knowmapped.com/
---
