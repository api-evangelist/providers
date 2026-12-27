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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://getclair.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getclair
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getclair.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/66cded96fc6449eec10d942a/68c9b8fc52b7e5dcd7093db6_Privacy%20Policy.All%20(9.9.25).pdf
- group: operate
  title: ''
  type: Support
  url: https://getclair.com/knowledge
- group: build
  href: https://artifacts.apis.io/clair/packages/clair-packages.yml
  title: ''
  type: Packages
  url: packages/clair-packages.yml
- group: build
  href: https://artifacts.apis.io/clair/packages/clair-packages.yml
  title: ''
  type: SDKs
  url: packages/clair-packages.yml
- group: design
  href: https://artifacts.apis.io/clair/components/clair-components.yml
  title: ''
  type: Components
  url: components/clair-components.yml
- group: operate
  href: https://artifacts.apis.io/clair/changelog/clair-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clair-changelog.yml
- group: design
  href: https://artifacts.apis.io/clair/lifecycle/clair-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clair-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/clair/security/clair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clair-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clair/llms/clair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clair-llms.txt
- group: other
  href: https://artifacts.apis.io/clair/privacy/clair-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clair-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Clair runs a partner REST API for earned wage access but ships its API documentation only to contracted partners via getclair.com/partner ("contact sales@getclair.com / schedule a demo") — there is no developer subdomain at all (developer., developers., docs. and api-docs..getclair.com are all NXDOMAIN) and api.getclair.com answers every path, including a control path that cannot exist, with the same 403 Cloudflare page.
  evidence:
  - status: 403
    url: https://api.getclair.com/openapi.json
  - status: 403
    url: https://api.getclair.com/zzz-control-path-does-not-exist-9987
  - status: 404
    url: https://getclair.com/.well-known/agent-card.json
  - status: 404
    url: https://getclair.com/llms.txt
  - status: 200
    url: https://status.getclair.com/
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: Clair Inc is a New York-based financial technology company that provides free, compliant On-Demand Pay (earned wage access) as an embedded service inside the payroll, time-and-attendance and workforce-management platforms employees already use. Rather than selling a consumer app, Clair partners with platforms — Gusto Embedded Payroll, Check, 7shifts and others — and connects to them over a partner REST API that transmits employee, employment and attendance data, which Clair's underwriting engine uses to originate 0% APR earned wage advances through its FDIC-insured partner bank, Pathward N.A. Partners embed a Clair-hosted user experience (a WebView component, distributed for iOS as Swift packages) so employees can take an advance, review history and handle loan servicing without a separate login. Clair has raised roughly $218M in total capital, including a $23.2M Series B in May 2025.
image: https://avatars.githubusercontent.com/getclair
layout: provider
modified: '2026-08-09'
name: Clair
nav: Providers
network: true
overview: 'Clair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Earned Wage Access, and On-Demand Pay.


  Clair''s developer surface includes support, changelog, and 11 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clair/clair-2026-09-02T145100.png
security:
- kind: domain-security
  name: Clair Domain Security
  slug: clair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clair
tags:
- Company
- Financial Services
- Fintech
- Earned Wage Access
- On-Demand Pay
- Payroll
- Embedded Finance
- Banking
- Human Resources
website: https://getclair.com/
---
