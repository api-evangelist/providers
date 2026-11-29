---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Cerbos Agentic Access
  operation_count: 22
  slug: cerbos-agentic-access
  summary_line: 22 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Cerbos PDP gRPC API exposes the cerbos.svc.v1.CerbosService and related management services on port 3593, with server reflection enabled. The gRPC interface is the highest-performance way to embed
  name: Cerbos PDP gRPC API
  slug: cerbos-pdp-grpc-api
- description: Cerbos implements the OpenID AuthZEN authorization API specification, exposing standards-compliant single-evaluation, batch-evaluations, and well-known metadata endpoints so that any AuthZEN-conforman
  name: Cerbos AuthZEN API
  slug: cerbos-authzen-api
- description: The Cerbos Admin API provides management capabilities such as policy add/get/list, schema management, and audit log access on the running PDP. It is intended for administrative use and is gated by HTT
  name: Cerbos PDP Admin API
  slug: cerbos-admin-api
- description: Cerbos Hub is the cloud-hosted Policy Administration Point (PAP) that manages policy authoring, versioning, validation, and distribution to Cerbos PDPs across environments. It also provides decision l
  name: Cerbos Hub API
  slug: cerbos-hub-api
- description: Cerbos Synapse is the enrichment and orchestration component that fetches identity, resource, and relationship attributes from external systems and translates infrastructure protocols (HTTP, gRPC, Gra
  name: Cerbos Synapse
  slug: cerbos-synapse
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Audit and decision log access (Admin API).
  name: Cerbos Admin Audit API
  slug: cerbos-admin-audit-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Policy management (Admin API).
  name: Cerbos Admin Policies API
  slug: cerbos-admin-policies-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: JSON schema management (Admin API).
  name: Cerbos Admin Schemas API
  slug: cerbos-admin-schemas-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Policy store administration (Admin API).
  name: Cerbos Admin Store API
  slug: cerbos-admin-store-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Evaluate authorization decisions.
  name: Cerbos Check API
  slug: cerbos-check-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Generate query plans for resource filtering.
  name: Cerbos Plan API
  slug: cerbos-plan-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: PDP server metadata.
  name: Cerbos Server API
  slug: cerbos-server-api
- baseURL: localhost:3593
  baseurl_source: declared
  description: OpenID AuthZEN standards-compliant evaluation endpoints.
  name: Cerbos Auth ZEN API
  slug: cerbos-auth-zen-api
artifact_total: 60
collections:
- collection_type: open
  name: Cerbos PDP REST Admin Audit API
  slug: open-cerbos-admin-audit-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Policies API
  slug: open-cerbos-admin-policies-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Schemas API
  slug: open-cerbos-admin-schemas-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Store API
  slug: open-cerbos-admin-store-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit AuthZEN API
  slug: open-cerbos-authzen-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Check API
  slug: open-cerbos-check-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Plan API
  slug: open-cerbos-plan-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Server API
  slug: open-cerbos-server-api
- collection_type: open
  name: Cerbos PDP REST API
  slug: open-cerbos
common:
- group: commercial
  href: https://artifacts.apis.io/cerbos/plans/cerbos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cerbos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cerbos/rate-limits/cerbos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cerbos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cerbos/finops/cerbos-finops.yml
  title: ''
  type: FinOps
  url: finops/cerbos-finops.yml
- group: other
  href: https://artifacts.apis.io/cerbos/capabilities/cerbos-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cerbos-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cerbos/cerbos/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cerbos/cerbos/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/cerbos/agentic-access/cerbos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cerbos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cerbos/security/cerbos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerbos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cerbos/authentication/cerbos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cerbos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cerbos.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cerbos.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cerbos.dev/cerbos/latest/quickstart
- group: other
  title: ''
  type: API
  url: https://docs.cerbos.dev/cerbos/latest/api/index
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.cerbos.dev/cerbos/latest/api/swagger.json
- group: other
  title: ''
  type: Hub
  url: https://hub.cerbos.cloud/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cerbos/cerbos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cerbos
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cerbos/cerbos
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cerbos/cerbos/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/cerbos/cerbos/releases
- group: company
  title: ''
  type: Blog
  url: https://www.cerbos.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cerbos.dev/pricing
- group: other
  title: ''
  type: CaseStudies
  url: https://www.cerbos.dev/case-studies
- group: other
  title: ''
  type: Customers
  url: https://www.cerbos.dev/customers
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/cerbos/shared_invite/zt-1a99bp8d6-fJiaY7lpDRRUe4UB1u35Yw
- group: other
  title: ''
  type: X
  url: https://x.com/CerbosDev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cerbos
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cerbos
- group: commercial
  title: ''
  type: License
  url: https://github.com/cerbos/cerbos/blob/main/LICENSE
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.cerbos.dev/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cerbos.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cerbos.dev/privacy
- group: other
  title: ''
  type: Playground
  url: https://play.cerbos.dev
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/r/cerbos/cerbos
- group: build
  title: ''
  type: SDKs
  url: ''
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/cerbos/skills
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cerbos.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cerbos/terms/cerbos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cerbos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cerbos/privacy/cerbos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerbos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerbos/eligibility/cerbos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cerbos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cerbos/ai-preferences/cerbos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cerbos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cerbos/data-license/cerbos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cerbos-data-license.yml
created: '2026-03-25'
description: Cerbos is an open-core, language-agnostic, scalable authorization platform that decouples access control from application code by externalizing fine-grained, context-aware permission decisions into policy-as-code. Authorization is expressed in YAML policies supporting RBAC, ABAC, PBAC, and ReBAC, evaluated by a stateless Policy Decision Point (PDP) that delivers sub-millisecond decisions at scale. The platform consists of the open-source Cerbos PDP (Apache 2.0), Cerbos Hub control plane (PAP), Cerbos Synapse enrichment layer, and PEP SDKs for Go, Java, JavaScript / TypeScript, .NET, PHP, Python, Ruby, and Rust. The PDP exposes both REST (port 3592) and gRPC (port 3593) interfaces, an Admin API, and standards- compliant OpenID AuthZEN endpoints, with query-plan adapters for Prisma and SQLAlchemy.
features:
- name: Policy as Code
- name: YAML Policies
- name: RBAC
- name: ABAC
- name: PBAC
- name: ReBAC
- name: Derived Roles
- name: Sub-Millisecond Decisions
- name: Stateless PDP
- name: REST and gRPC APIs
- name: AuthZEN Standard
- name: Query Plan Generation
- name: Audit Logs
- name: Policy Versioning
- name: Schema Validation
- name: Multiple Storage Backends
- name: Sidecar Deployment
- name: Embedded PDP
- name: Apache 2.0 License
finops:
- has_sources: true
  method: derived
  name: Cerbos Finops
  primary_unit: monthly active principals
  service_category: ''
  slug: cerbos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cerbos.png
layout: provider
modified: '2026-05-19'
name: Cerbos
nav: Providers
network: true
overview: 'Cerbos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin Audit API, Admin Policies API, Admin Schemas API, and 10 more. Tagged areas include ABAC, Access Control, Authorization, AuthZEN, and Open Source.


  The Cerbos catalog on APIs.io includes 1 Spectral governance ruleset.


  Cerbos'' developer surface includes authentication, documentation, getting-started guide, GitHub presence, release notes, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Cerbos Plans Pricing
  plan_count: 5
  slug: cerbos-plans-pricing
- name: Cerbos Price Estimates
  plan_count: 0
  slug: cerbos-price-estimates
random_paper: 14
rate_limits:
- limit_count: 5
  name: Cerbos Rate Limits
  slug: cerbos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Cerbos API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: cerbos-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    - against: base
      contribution: 1.56
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.98
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 13.6
    contract_quality: 47.9
    developer_ergonomics: 68.3
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cerbos/cerbos-2026-06-20T174139.png
security:
- kind: authentication
  name: Cerbos Authentication
  slug: cerbos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cerbos Domain Security
  slug: cerbos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: cerbos-policy
  slug: cerbos-policy
slug: cerbos
tags:
- ABAC
- Access Control
- Authorization
- AuthZEN
- Open Source
- PBAC
- PDP
- Permissions
- Policy as Code
- RBAC
- ReBAC
- Zero Trust
use_cases:
- name: Multi-Tenant SaaS Authorization
- name: API Authorization
- name: AI Agent Access Control
- name: MCP Server Security
- name: RAG Access Control
- name: Non-Human Identity Authorization
- name: Zero Trust Enforcement
- name: Compliance (SOC 2, HIPAA, GDPR, FedRAMP, PCI DSS)
- name: Fintech Permissions
- name: Healthcare Permissions
website: https://www.cerbos.dev
---
