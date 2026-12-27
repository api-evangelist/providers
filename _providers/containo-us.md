---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: containo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: containo API
  slug: containo-us-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/containo-us/vendors/containo-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/containo-us-vendors.yml
- group: design
  href: https://artifacts.apis.io/containo-us/rules/containo-us-rules.yml
  title: ''
  type: Spectral
  url: rules/containo-us-rules.yml
- group: design
  href: https://artifacts.apis.io/containo-us/vocabulary/containo-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/containo-us-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/containo-us/cli/containo-us-cli.yml
  title: ''
  type: CLI
  url: cli/containo-us-cli.yml
- group: operate
  href: https://artifacts.apis.io/containo-us/changelog/containo-us-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/containo-us-changelog.yml
- group: auth
  href: https://artifacts.apis.io/containo-us/authentication/containo-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/containo-us-authentication.yml
- group: design
  href: https://artifacts.apis.io/containo-us/conformance/containo-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/containo-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/containo-us/llms/containo-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/containo-us-llms.txt
- group: other
  href: https://artifacts.apis.io/containo-us/hosts/containo-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/containo-us-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traefik.io/legal/terms-of-services-20190401
- group: auth
  title: ''
  type: Security
  url: https://traefik.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traefik.io/legal/privacy-and-cookie-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://traefik.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://traefik.io/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traefik
- group: company
  title: ''
  type: Blog
  url: https://traefik.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.traefik.io/traefik-enterprise/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.containo.us/
- group: company
  title: ''
  type: Website
  url: https://containo.us/
- group: auth
  href: https://artifacts.apis.io/containo-us/security/containo-us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/containo-us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/containo-us/security/containo-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/containo-us-domain-security.yml
created: '2026-12-14'
description: Containo is a venture‑backed technology startup that was identified in the API Evangelist harvest backlog. While detailed public information is limited, the company is listed as being backed by Balderton Capital and appears in venture‑portfolio sources. Its focus and product offerings are not publicly documented, and no official website resolves to a company‑specific domain. This entry serves as a placeholder for future enrichment as more information becomes available.
image: https://traefik.io/images/traefik-labs-cover.png
layout: provider
modified: '2026-12-14'
name: containo
nav: Providers
network: true
overview: 'containo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Gateway, API Management, Kubernetes Ingress, AI Gateway, and MCP Gateway.


  The containo catalog on APIs.io includes 1 Spectral governance ruleset.


  containo''s developer surface includes CLI, changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: containo API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: containo-us-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 29.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: containo Authentication
  slug: containo-us-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: containo Domain Security
  slug: containo-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: containo Vulnerability Disclosure
  slug: containo-us-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: containo-us
tags:
- API Gateway
- API Management
- Kubernetes Ingress
- AI Gateway
- MCP Gateway
- Cloud‑Native Proxy
website: https://containo.us/
---
