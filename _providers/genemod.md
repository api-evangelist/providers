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
- group: agent
  href: https://artifacts.apis.io/genemod/llms/genemod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genemod-llms.txt
- group: auth
  href: https://artifacts.apis.io/genemod/well-known/genemod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genemod-security.txt
- group: agent
  href: https://artifacts.apis.io/genemod/well-known/genemod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genemod-well-known.yml
- group: other
  href: https://artifacts.apis.io/genemod/hosts/genemod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genemod-hosts.yml
- group: other
  href: https://artifacts.apis.io/genemod/vendors/genemod-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genemod-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genemod.net/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.genemod.net/
- group: auth
  title: ''
  type: Security
  url: https://genemod.net/products/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genemod.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://genemod.net/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://genemod.net/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://genemod.net/professional-services
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genemod
- group: auth
  href: https://artifacts.apis.io/genemod/security/genemod-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genemod-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genemod/security/genemod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genemod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genemod.net/
coverage:
  checked: '2026-12-02'
  detail: The API documentation at https://genemod.net/docs/api provides examples but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://genemod.net/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Genemod provides AI‑powered Laboratory Information Management System (LIMS) and Electronic Lab Notebook (ELN) software for biotech laboratories. Their platform enables scientists to manage samples, inventory, experiments, and equipment in a unified, cloud‑based environment, accelerating research workflows and ensuring data integrity. With features like real‑time collaboration, automated data capture, and compliance reporting, Genemod helps life‑science teams streamline operations and focus on discovery.
image: https://genemod.net/genemod_banner.png
layout: provider
modified: '2026-12-02'
name: Genemod
nav: Providers
network: true
overview: 'Genemod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LIMS, ELN, Biotechnology, Laboratory, and Software-as-a-Service.


  Genemod''s developer surface includes pricing, documentation, getting-started guide, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genemod/genemod-2026-12-08T211607.png
security:
- kind: domain-security
  name: Genemod Domain Security
  slug: genemod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Genemod Vulnerability Disclosure
  slug: genemod-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: genemod
tags:
- LIMS
- ELN
- Biotechnology
- Laboratory
- Software-as-a-Service
website: https://genemod.net/
---
