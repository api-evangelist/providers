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
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nxtcure-labs/well-known/nxtcure-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nxtcure-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/nxtcure-labs/hosts/nxtcure-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nxtcure-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/nxtcure-labs/integrations/nxtcure-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nxtcure-labs-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/nxtcure-labs/security/nxtcure-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nxtcure-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nxtcure.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nxtcure.com/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nxtcure.com/privacypolicy
created: '2026-12-23'
description: Nxtcure Labs is a Y Combinator-backed company founded at Harvard University that describes itself as a full-stack AI-driven contract research organization (CRO). Its GalenOps / Galen platform runs clinical trials end to end with purpose-built AI agents covering feasibility, site start-up, operations, monitoring, data, safety, biostatistics and documentation, routing every action with clinical, safety, regulatory or financial consequence to a single human review queue. A second branch, in development, builds mechanistic digital twins of patients and preclinical animals to forecast study outcomes, and the company offers licensing of its modules. No public developer API or documentation is published on its site.
image: https://nxtcure.com/icon.png
layout: provider
modified: '2026-12-23'
name: Nxtcure Labs
nav: Providers
network: true
overview: Nxtcure Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Contract Research Organization, Artificial Intelligence, and AI Agents.
plans:
- name: Nxtcure Labs Plans Pricing
  plan_count: 0
  slug: nxtcure-labs-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Nxtcure Labs Rate Limits
  slug: nxtcure-labs-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nxtcure Labs Domain Security
  slug: nxtcure-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nxtcure-labs
tags:
- Company
- Clinical Trials
- Contract Research Organization
- Artificial Intelligence
- AI Agents
- Digital Twin
- Oncology
- Healthcare
- Life Sciences
website: https://nxtcure.com
---
