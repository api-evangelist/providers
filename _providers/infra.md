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
  - '{''url'': ''https://infrahq.com'', ''status'': 301, ''note'': ''declared website redirects to https://github.com/infrahq/infra — a different registrable domain (infrahq.com -> github.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Authentication API from Infra — 9 operation(s) for authentication.
  name: Infra Authentication API
  slug: infra-authentication-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Destinations API from Infra — 3 operation(s) for destinations.
  name: Infra Destinations API
  slug: infra-destinations-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Grants API from Infra — 2 operation(s) for grants.
  name: Infra Grants API
  slug: infra-grants-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Groups API from Infra — 3 operation(s) for groups.
  name: Infra Groups API
  slug: infra-groups-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Organizations API from Infra — 3 operation(s) for organizations.
  name: Infra Organizations API
  slug: infra-organizations-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Providers API from Infra — 2 operation(s) for providers.
  name: Infra Providers API
  slug: infra-providers-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Settings API from Infra — 2 operation(s) for settings.
  name: Infra Settings API
  slug: infra-settings-api
- baseURL: https://api.infrahq.com
  baseurl_source: declared
  description: The Users API from Infra — 4 operation(s) for users.
  name: Infra Users API
  slug: infra-users-api
arazzos:
- description: Create an identity for automation and issue an access key it can use for CI/CD or API calls.
  name: Create a user and issue an access key
  slug: infra-issue-access-key
- description: Create a user, put them in a group, and grant the group access to a destination.
  name: Onboard a user and grant destination access
  slug: infra-onboard-and-grant
artifact_total: 24
collections:
- collection_type: open
  name: Infra Authentication API
  slug: open-infra-authentication-api
- collection_type: open
  name: Infra Authentication Destinations API
  slug: open-infra-destinations-api
- collection_type: open
  name: Infra Authentication Grants API
  slug: open-infra-grants-api
- collection_type: open
  name: Infra Authentication Groups API
  slug: open-infra-groups-api
- collection_type: open
  name: Infra Authentication Organizations API
  slug: open-infra-organizations-api
- collection_type: open
  name: Infra Authentication Providers API
  slug: open-infra-providers-api
- collection_type: open
  name: Infra Authentication Settings API
  slug: open-infra-settings-api
- collection_type: open
  name: Infra Authentication Users API
  slug: open-infra-users-api
common:
- group: other
  href: https://artifacts.apis.io/infra/capabilities/infra-capability-edges.yml
  title: Infra Business Capability Map
  type: CapabilityMap
  url: capabilities/infra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infra/mcp/infra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infra-mcp.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/infrahq/infra/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/infrahq/infra/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/infrahq/infra/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://infrahq.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/infrahq/infra/tree/main/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/infrahq/infra/blob/main/docs/reference/api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/infrahq/infra/blob/main/docs/quickstart.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infrahq
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/infrahq/infra
- group: docs
  href: https://artifacts.apis.io/infra/openapi/_original/infra-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/infra-openapi-original.json
- group: build
  href: https://artifacts.apis.io/infra/packages/infra-packages.yml
  title: ''
  type: Packages
  url: packages/infra-packages.yml
- group: build
  href: https://artifacts.apis.io/infra/packages/infra-packages.yml
  title: ''
  type: SDKs
  url: packages/infra-packages.yml
- group: build
  href: https://artifacts.apis.io/infra/cli/infra-cli.yml
  title: ''
  type: CLI
  url: cli/infra-cli.yml
- group: auth
  href: https://artifacts.apis.io/infra/authentication/infra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infra-authentication.yml
- group: design
  href: https://artifacts.apis.io/infra/conventions/infra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infra-conventions.yml
- group: design
  href: https://artifacts.apis.io/infra/errors/infra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infra/lifecycle/infra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infra-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/infra/changelog/infra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infra-changelog.yml
- group: design
  href: https://artifacts.apis.io/infra/conformance/infra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infra-conformance.yml
- group: design
  href: https://artifacts.apis.io/infra/data-model/infra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infra-data-model.yml
- group: auth
  href: https://artifacts.apis.io/infra/security/infra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infra-domain-security.yml
- group: other
  href: https://artifacts.apis.io/infra/overlays/infra-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infra-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/infra/llms/infra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infra-llms.txt
- group: agent
  href: https://artifacts.apis.io/infra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infra/arazzo/infra-onboard-and-grant.yml
  title: Onboard a user and grant destination access
  type: Arazzo
  url: arazzo/infra-onboard-and-grant.yml
- group: design
  href: https://artifacts.apis.io/infra/arazzo/infra-issue-access-key.yml
  title: Create a user and issue an access key
  type: Arazzo
  url: arazzo/infra-issue-access-key.yml
created: '2026-07-17'
description: 'Infra is open-source authentication and access management for infrastructure. It grants short-lived, identity-based access to Kubernetes clusters, servers, and databases by connecting an organization''s OIDC identity providers (Okta, Google, Azure AD, and others) to fine-grained grants on destination resources. Users and groups receive least-privilege roles, access keys are issued for CI/CD and API automation, and the `infra` CLI lets engineers list and switch into destinations. The project was originally added to the API Evangelist network as an 8vc portfolio lead; the hosted service at api.infrahq.com has since wound down (infrahq.com now redirects to the GitHub repository), but the source, OpenAPI spec, CLI, and Go client remain available under the Elastic License 2.0 (core) and MIT (SDK and connectors). Final release: v0.21.0.'
image: https://avatars.githubusercontent.com/u/85984819
layout: provider
modified: '2026-07-19'
name: Infra
nav: Providers
network: true
overview: 'Infra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Destinations API, Grants API, and 5 more. Tagged areas include Company, Identity, Identity and Access Management, Authentication, and Authorization.


  The Infra catalog on APIs.io includes 1 Spectral governance ruleset.


  Infra''s developer surface includes documentation, API reference, getting-started guide, CLI, authentication, changelog, and 22 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Infra API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 2
  slug: infra-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 43.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infra/infra-2026-07-25T222422.png
security:
- kind: authentication
  name: Infra Authentication
  slug: infra-authentication
  summary_line: http-bearer · 4 schemes
- kind: domain-security
  name: Infra Domain Security
  slug: infra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Grant a user or group access to a destination
  slug: infra-grant-access
  url: https://artifacts.apis.io/infra/skills/infra-grant-access.md
- name: Issue and manage Infra access keys
  slug: infra-manage-access-keys
  url: https://artifacts.apis.io/infra/skills/infra-manage-access-keys.md
- name: Onboard a user and place them in a group with access
  slug: infra-onboard-identity
  url: https://artifacts.apis.io/infra/skills/infra-onboard-identity.md
slug: infra
tags:
- Company
- Identity
- Identity and Access Management
- Authentication
- Authorization
- Infrastructure
- Kubernetes
- OpenID Connect
- Security
- Open Source
website: https://infrahq.com
---
