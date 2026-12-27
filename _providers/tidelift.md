---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 2
  name: Tidelift Agentic Access
  operation_count: 72
  slug: tidelift-agentic-access
  summary_line: 72 operations · 33 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Alignments API from Tidelift — 4 operation(s) for alignments.
  name: Tidelift Alignments API
  slug: tidelift-alignments-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Attestations API from Tidelift — 2 operation(s) for attestations.
  name: Tidelift Attestations API
  slug: tidelift-attestations-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: A [Tidelift API key](https://docs.tidelift.com/article/79-api-authentication) is required for all endpoints. If a particular type of API key is required it will be noted on the path. <SecurityDefiniti
  name: Tidelift Authentication API
  slug: tidelift-authentication-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: '* curl ``` curl -H "Accept: application/json" \ -H "Authorization: bearer <your Tidelift API key>" \ https://api.tidelift.com/external-api/v1/packages/pypi/urllib3 ``` More detailed examples can be fo'
  name: Tidelift Basic Examples API
  slug: tidelift-basic-examples-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Catalog Releases API from Tidelift — 7 operation(s) for catalog releases.
  name: Tidelift Catalog Releases API
  slug: tidelift-catalog-releases-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Catalogs API from Tidelift — 9 operation(s) for catalogs.
  name: Tidelift Catalogs API
  slug: tidelift-catalogs-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The CatalogStandards API from Tidelift — 3 operation(s) for catalogstandards.
  name: Tidelift CatalogStandards API
  slug: tidelift-catalogstandards-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Groups API from Tidelift — 5 operation(s) for groups.
  name: Tidelift Groups API
  slug: tidelift-groups-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Licenses API from Tidelift — 5 operation(s) for licenses.
  name: Tidelift Licenses API
  slug: tidelift-licenses-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Packages API from Tidelift — 6 operation(s) for packages.
  name: Tidelift Packages API
  slug: tidelift-packages-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Projects API from Tidelift — 6 operation(s) for projects.
  name: Tidelift Projects API
  slug: tidelift-projects-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Releases API from Tidelift — 5 operation(s) for releases.
  name: Tidelift Releases API
  slug: tidelift-releases-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Reports API from Tidelift — 3 operation(s) for reports.
  name: Tidelift Reports API
  slug: tidelift-reports-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Users API from Tidelift — 1 operation(s) for users.
  name: Tidelift Users API
  slug: tidelift-users-api
- baseURL: https://api.tidelift.com/external-api
  baseurl_source: declared
  description: The Vulnerabilities API from Tidelift — 2 operation(s) for vulnerabilities.
  name: Tidelift Vulnerabilities API
  slug: tidelift-vulnerabilities-api
arazzos:
- description: Validate the API key, look up a package and a release, and pull the release's vulnerabilities.
  name: Tidelift — package vulnerability check
  slug: tidelift-package-vulnerability-check.arazzo
artifact_total: 40
asyncapis:
- description: ''
  name: Tidelift Webhooks
  slug: tidelift-webhooks
collections:
- collection_type: open
  name: Tidelift External Alignments API
  slug: open-tidelift-alignments-api
- collection_type: open
  name: Tidelift External Alignments Attestations API
  slug: open-tidelift-attestations-api
- collection_type: open
  name: Tidelift External Alignments Authentication API
  slug: open-tidelift-authentication-api
- collection_type: open
  name: Tidelift External Alignments Basic Examples API
  slug: open-tidelift-basic-examples-api
- collection_type: open
  name: Tidelift External Alignments Catalog Releases API
  slug: open-tidelift-catalog-releases-api
- collection_type: open
  name: Tidelift External Alignments Catalogs API
  slug: open-tidelift-catalogs-api
- collection_type: open
  name: Tidelift External Alignments CatalogStandards API
  slug: open-tidelift-catalogstandards-api
- collection_type: open
  name: Tidelift External Alignments Groups API
  slug: open-tidelift-groups-api
- collection_type: open
  name: Tidelift External Alignments Licenses API
  slug: open-tidelift-licenses-api
- collection_type: open
  name: Tidelift External Alignments Packages API
  slug: open-tidelift-packages-api
- collection_type: open
  name: Tidelift External Alignments Projects API
  slug: open-tidelift-projects-api
- collection_type: open
  name: Tidelift External Alignments Releases API
  slug: open-tidelift-releases-api
- collection_type: open
  name: Tidelift External Alignments Reports API
  slug: open-tidelift-reports-api
- collection_type: open
  name: Tidelift External Alignments Users API
  slug: open-tidelift-users-api
- collection_type: open
  name: Tidelift External Alignments Vulnerabilities API
  slug: open-tidelift-vulnerabilities-api
common:
- group: other
  href: https://artifacts.apis.io/tidelift/capabilities/tidelift-capability-edges.yml
  title: Tidelift Business Capability Map
  type: CapabilityMap
  url: capabilities/tidelift-capability-edges.yml
- group: other
  title: Sonar
  type: ParentCompany
  url: https://apis.io/providers/sonar/
- group: company
  title: ''
  type: Website
  url: https://tidelift.com
- group: other
  href: https://artifacts.apis.io/tidelift/overlays/tidelift-subscriber-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tidelift-subscriber-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tidelift.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://support.tidelift.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://api.tidelift.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tidelift.com/article/79-api-authentication
- group: operate
  title: ''
  type: Support
  url: https://support.tidelift.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://tidelift.com/subscription/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tidelift
- group: build
  title: ''
  type: Postman
  url: https://github.com/tidelift/tidelift-api-postman
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tidelift.com/
- group: auth
  href: https://artifacts.apis.io/tidelift/authentication/tidelift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tidelift-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tidelift/agentic-access/tidelift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tidelift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tidelift/security/tidelift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tidelift-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tidelift.com/security
- group: auth
  href: https://artifacts.apis.io/tidelift/security/tidelift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidelift-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tidelift/well-known/tidelift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tidelift-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tidelift/well-known/tidelift-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tidelift-security.txt
- group: build
  href: https://artifacts.apis.io/tidelift/packages/tidelift-packages.yml
  title: ''
  type: Packages
  url: packages/tidelift-packages.yml
- group: build
  href: https://artifacts.apis.io/tidelift/packages/tidelift-packages.yml
  title: ''
  type: SDKs
  url: packages/tidelift-packages.yml
- group: build
  href: https://artifacts.apis.io/tidelift/cli/tidelift-cli.yml
  title: ''
  type: CLI
  url: cli/tidelift-cli.yml
- group: agent
  href: https://artifacts.apis.io/tidelift/mcp/tidelift-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tidelift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tidelift/llms/tidelift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tidelift-llms.txt
- group: design
  href: https://artifacts.apis.io/tidelift/conventions/tidelift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tidelift-conventions.yml
- group: design
  href: https://artifacts.apis.io/tidelift/errors/tidelift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tidelift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tidelift/conformance/tidelift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tidelift-conformance.yml
- group: design
  href: https://artifacts.apis.io/tidelift/lifecycle/tidelift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tidelift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tidelift/data-model/tidelift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tidelift-data-model.yml
- group: design
  href: https://artifacts.apis.io/tidelift/asyncapi/tidelift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tidelift-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tidelift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tidelift/arazzo/tidelift-package-vulnerability-check.arazzo.yml
  title: Tidelift — package vulnerability check
  type: Arazzo
  url: arazzo/tidelift-package-vulnerability-check.arazzo.yml
created: '2026-07-17'
description: Tidelift provides open-source software supply-chain management for enterprises. Its platform combines package intelligence (maintenance, quality, end-of-life, and vulnerability signals) with catalogs of approved dependencies, policy and license standards enforcement, SBOM import/export, and "alignment" of projects against an organization's standards. Tidelift is distinctive for paying the open-source maintainers ("lifters") behind the packages enterprises rely on. The Tidelift External API (OpenAPI 3.0, Bearer API-key auth) exposes catalogs, violations, projects, groups, packages, releases, vulnerabilities, licenses, and reporting. Tidelift was acquired by Sonar in 2025; the API and developer surface remain active.
image: https://api.tidelift.com/docs/assets/tidelift_logo.png
layout: provider
modified: '2026-09-16'
name: Tidelift
nav: Providers
network: true
overview: 'Tidelift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Alignments API, Attestations API, Authentication API, and 12 more. Tagged areas include Company, Open Source, Software Supply Chain, Dependency Management, and Application Security.


  The Tidelift catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tidelift''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, CLI, and 26 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Tidelift API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 10
  slug: tidelift-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tidelift/tidelift-2026-08-17T082353.png
security:
- kind: authentication
  name: Tidelift Authentication
  slug: tidelift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tidelift Domain Security
  slug: tidelift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tidelift Vulnerability Disclosure
  slug: tidelift-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Align a project against a catalog
  slug: tidelift-align-project
  url: https://artifacts.apis.io/tidelift/skills/tidelift-align-project.md
- name: Check catalog policy violations
  slug: tidelift-check-catalog-violations
  url: https://artifacts.apis.io/tidelift/skills/tidelift-check-catalog-violations.md
- name: Look up package and release intelligence
  slug: tidelift-lookup-package-intelligence
  url: https://artifacts.apis.io/tidelift/skills/tidelift-lookup-package-intelligence.md
slug: tidelift
tags:
- Company
- Open Source
- Software Supply Chain
- Dependency Management
- Application Security
- SBOM
- License Compliance
- Vulnerability Management
- Developer Tools
website: https://tidelift.com
---
