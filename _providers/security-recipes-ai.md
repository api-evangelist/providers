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
api_count: 1
apis:
- description: API providing CVE catalog and security recipe data.
  name: Security Recipes API
  slug: security-recipes-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/security-recipes-ai/conformance/security-recipes-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/security-recipes-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/security-recipes-ai/llms/security-recipes-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/security-recipes-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/security-recipes-ai/hosts/security-recipes-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/security-recipes-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/stevologic/security-recipes.ai/security/advisories/new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stevologic
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.security-recipes.ai/
- group: auth
  href: https://artifacts.apis.io/security-recipes-ai/security/security-recipes-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/security-recipes-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://security-recipes.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://security-recipes.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://security-recipes.ai/api/cve-catalog/manifest.json
- group: start
  title: ''
  type: GettingStarted
  url: https://security-recipes.ai/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://security-recipes.ai/about/
coverage:
  checked: '2026-11-24'
  detail: Documentation provides HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://security-recipes.ai/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Security Recipes is an open-source knowledge base for people and AI coding agents working on vulnerability remediation. It combines a synchronized CVE catalog with practical, reviewable playbooks that require evidence, testing, rollback, and a human decision before changes are merged or deployed. The project is maintained publicly on GitHub and provides documentation, quickstart guides, and API endpoints for CVE data.
image: https://security-recipes.ai/images/og-card.png
layout: provider
modified: '2026-11-23'
name: Security Recipes
nav: Providers
network: true
overview: 'Security Recipes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Open Source, Vulnerability-Remediation, Artificial Intelligence, and Knowledge Base.


  Security Recipes'' developer surface includes documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Security Recipes Domain Security
  slug: security-recipes-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: security-recipes-ai
tags:
- Security
- Open Source
- Vulnerability-Remediation
- Artificial Intelligence
- Knowledge Base
website: https://security-recipes.ai/
---
