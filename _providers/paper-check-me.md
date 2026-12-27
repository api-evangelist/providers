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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for PaperCheck AI-powered writing and plagiarism detection service
  name: PaperCheck API
  slug: papercheck-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/paper-check-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paper-check-me/llms/paper-check-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paper-check-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/paper-check-me/well-known/paper-check-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paper-check-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/paper-check-me/hosts/paper-check-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paper-check-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/paper-check-me/vendors/paper-check-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paper-check-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paper-check.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paper-check.me/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://paper-check.me/guides
- group: auth
  href: https://artifacts.apis.io/paper-check-me/security/paper-check-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paper-check-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paper-check.me/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation.
  evidence:
  - status: 200
    url: https://paper-check.me/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PaperCheck provides an AI-powered writing and plagiarism detection service for academic papers. Users can upload their documents and receive a detailed analysis that highlights potential plagiarism, AI‑generated text, and originality scores. The platform offers a free tier allowing up to 10,000 words per check, with sentence‑by‑sentence highlights and suggestions for improvement. It targets students, researchers, and educators seeking reliable tools to ensure academic integrity and improve writing quality.
image: https://paper-check.me/papercheck-cover.png
layout: provider
modified: '2026-11-20'
name: PaperCheck
nav: Providers
network: true
overview: 'PaperCheck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Writing, Plagiarism, Academic, and Tool.


  PaperCheck''s developer surface includes documentation and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 18.4
      score: 9.7
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PaperCheck Domain Security
  slug: paper-check-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paper-check-me
tags:
- Artificial Intelligence
- Writing
- Plagiarism
- Academic
- Tool
website: https://paper-check.me/
---
