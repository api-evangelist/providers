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
  - '{''url'': ''https://conjur.org'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/idira/machine/secrets-management — a different registrable domain (conjur.org -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cyberark.github.io/conjur
  baseurl_source: declared
  description: REST API for authenticating machine and human identities, retrieving and rotating secrets, loading policy-as-code, and inspecting RBAC roles and resources. Compatible with Conjur OSS and CyberArk Secr
  name: Conjur / CyberArk Secrets Manager API
  slug: conjur-cyberark-secrets-manager-api
artifact_total: 16
collections:
- collection_type: open
  name: API Collection
  slug: open-authentication
- collection_type: open
  name: API Collection
  slug: open-cert-auth
- collection_type: open
  name: API Collection
  slug: open-host-factory
- collection_type: open
  name: API Collection
  slug: open-policies
- collection_type: open
  name: API Collection
  slug: open-public-keys
- collection_type: open
  name: API Collection
  slug: open-resources
- collection_type: open
  name: API Collection
  slug: open-roles
- collection_type: open
  name: API Collection
  slug: open-secrets
- collection_type: open
  name: API Collection
  slug: open-status
common:
- group: other
  title: CyberArk
  type: ParentCompany
  url: https://apis.io/providers/cyberark/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cyberark/conjur/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cyberark/conjur/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cyberark/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cyberark/conjur/blob/master/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://conjur.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cyberark.github.io/conjur/
- group: docs
  title: ''
  type: Documentation
  url: https://cyberark.github.io/conjur/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/cyberark/conjur-openapi-spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyberark
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cyberark/conjur
- group: auth
  href: https://artifacts.apis.io/conjur/authentication/conjur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conjur-authentication.yml
- group: build
  href: https://artifacts.apis.io/conjur/packages/conjur-packages.yml
  title: ''
  type: Packages
  url: packages/conjur-packages.yml
- group: build
  href: https://artifacts.apis.io/conjur/packages/conjur-packages.yml
  title: ''
  type: SDKs
  url: packages/conjur-packages.yml
- group: build
  href: https://artifacts.apis.io/conjur/cli/conjur-cli.yml
  title: ''
  type: CLI
  url: cli/conjur-cli.yml
- group: agent
  href: https://artifacts.apis.io/conjur/mcp/conjur-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conjur-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conjur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conjur/errors/conjur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conjur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conjur/conventions/conjur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conjur-conventions.yml
- group: design
  href: https://artifacts.apis.io/conjur/conformance/conjur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conjur-conformance.yml
- group: design
  href: https://artifacts.apis.io/conjur/data-model/conjur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conjur-data-model.yml
- group: design
  href: https://artifacts.apis.io/conjur/lifecycle/conjur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conjur-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/conjur/changelog/conjur-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conjur-changelog.yml
- group: agent
  href: https://artifacts.apis.io/conjur/llms/conjur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conjur-llms.txt
- group: auth
  href: https://artifacts.apis.io/conjur/security/conjur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conjur-domain-security.yml
created: '2026-07-17'
description: Conjur is CyberArk's open-source secrets management platform. It automatically secures secrets used by privileged users and machine identities across CI/CD, cloud, and Kubernetes environments. Conjur uses a role-based access control (RBAC) model, policy-as-code, and pluggable cloud-native authenticators (AWS IAM, Azure, GCP, Kubernetes, JWT, OIDC, LDAP) to issue short-lived access tokens and broker secret retrieval, rotation, and auditing. Originally Conjur Inc. (backed by Amplify Partners), it was acquired by CyberArk and is now part of Palo Alto Networks. The Conjur / CyberArk Secrets Manager REST API is published as an OpenAPI 3.1 definition with official Ruby, Python, Go, Java, and .NET client libraries, a CLI, and an official MCP server.
image: https://avatars.githubusercontent.com/u/30869256?v=4
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: CyberArk Secrets Manager MCP server
  slug: cyberark-secrets-manager-mcp-server
modified: '2026-07-18'
name: Conjur
nav: Providers
network: true
overview: 'Conjur publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: / CyberArk Secrets Manager API. Tagged areas include Company, Cybersecurity, Secrets Management, Identity and Access Management, and DevSecOps.


  Conjur''s developer surface includes documentation, API reference, authentication, CLI, changelog, and 20 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 46.3
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 32.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/conjur/conjur-2026-07-25T210258.png
security:
- kind: authentication
  name: Conjur Authentication
  slug: conjur-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Conjur Domain Security
  slug: conjur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate to Conjur and fetch a secret
  slug: conjur-authenticate-and-fetch-secret
  url: https://artifacts.apis.io/conjur/skills/conjur-authenticate-and-fetch-secret.md
- name: Load and update Conjur policy
  slug: conjur-load-policy
  url: https://artifacts.apis.io/conjur/skills/conjur-load-policy.md
- name: Store, read, and version secrets
  slug: conjur-manage-secrets
  url: https://artifacts.apis.io/conjur/skills/conjur-manage-secrets.md
slug: conjur
tags:
- Company
- Cybersecurity
- Secrets Management
- Identity and Access Management
- DevSecOps
- Kubernetes
- Machine Identity
- Open Source
website: https://conjur.org
---
