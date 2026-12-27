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
  - '{''url'': ''https://www.passbase.com'', ''status'': 302, ''note'': ''declared website redirects to https://parallelmarkets.com/?utm_source=passbase.com — a different registrable domain (passbase.com -> parallelmarkets.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Passbase Agentic Access
  operation_count: 6
  slug: passbase-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.passbase.com/verification/v2
  baseurl_source: declared
  description: Access verified identities, their resources and resource files.
  name: Passbase Identity API
  slug: passbase-identity-api
- baseURL: https://api.passbase.com/verification/v2
  baseurl_source: declared
  description: Read project settings and verification configuration.
  name: Passbase Project API
  slug: passbase-project-api
artifact_total: 11
asyncapis:
- description: ''
  name: Passbase Webhooks
  slug: passbase-webhooks
collections:
- collection_type: open
  name: Passbase Verifications Identity API
  slug: open-passbase-identity-api
- collection_type: open
  name: Passbase Verifications Identity Project API
  slug: open-passbase-project-api
common:
- group: other
  href: https://artifacts.apis.io/passbase/overlays/passbase-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/passbase-verification-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.passbase.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passbase
- group: build
  href: https://artifacts.apis.io/passbase/packages/passbase-packages.yml
  title: ''
  type: Packages
  url: packages/passbase-packages.yml
- group: build
  href: https://artifacts.apis.io/passbase/packages/passbase-packages.yml
  title: ''
  type: SDKs
  url: packages/passbase-packages.yml
- group: auth
  href: https://artifacts.apis.io/passbase/authentication/passbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passbase-authentication.yml
- group: agent
  href: https://artifacts.apis.io/passbase/mcp/passbase-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/passbase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/passbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/passbase/llms/passbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passbase-llms.txt
- group: design
  href: https://artifacts.apis.io/passbase/conventions/passbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/passbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/passbase/errors/passbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passbase/conformance/passbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passbase-conformance.yml
- group: design
  href: https://artifacts.apis.io/passbase/lifecycle/passbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/passbase-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passbase/data-model/passbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/passbase/asyncapi/passbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/passbase-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/passbase/security/passbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passbase-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/passbase/agentic-access/passbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passbase-agentic-access.yml
created: '2026-07-17'
description: Passbase was a developer-first identity verification (KYC) platform founded in Berlin and San Francisco that let companies verify users in seconds through facial comparison, liveness detection, and authenticity checks on government-issued IDs from 190+ countries. It shipped mobile and web client SDKs plus a server-side Verifications API (v2) for reading verified identities, their resources and data points, and project settings, with webhooks for verification lifecycle events. Passbase was acquired by Parallel Markets in March 2023; api.passbase.com and docs.passbase.com are no longer live, and this API Evangelist profile captures the last-published API surface reconstructed from the company's official OpenAPI-generated SDKs. Backed by Cowboy Ventures and Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/passbase.png
layout: provider
modified: '2026-07-20'
name: Passbase
nav: Providers
network: true
overview: 'Passbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Identity API and Project API. Tagged areas include Company, Security, Identity Verification, KYC, and Biometrics.


  The Passbase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Passbase''s developer surface includes authentication and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Passbase API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: passbase-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 17.9
      score: 10.9
      weight: 0.15
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/passbase/passbase-2026-08-07T191532.png
security:
- kind: authentication
  name: Passbase Authentication
  slug: passbase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Passbase Domain Security
  slug: passbase-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Fetch a verified identity and its resources
  slug: passbase-fetch-verified-identity
  url: https://artifacts.apis.io/passbase/skills/passbase-fetch-verified-identity.md
- name: Read project verification settings
  slug: passbase-read-project-settings
  url: https://artifacts.apis.io/passbase/skills/passbase-read-project-settings.md
slug: passbase
tags:
- Company
- Security
- Identity Verification
- KYC
- Biometrics
- Authentication
- Identity
- Compliance
website: https://www.passbase.com
---
