---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The GraphQL API the Probo console and automation clients use for organizations, frameworks, controls, internal controls, risks, audits, documents, privacy, access reviews, the compliance portal, cooki
  name: Probo Console GraphQL API
  slug: probo-console-graphql-api
- description: 'Remote Model Context Protocol server over Streamable HTTP that lets AI assistants read and change organization-scoped Probo compliance records through tools generated from the provider specification. '
  name: Probo MCP Server
  slug: probo-mcp-server
- description: 'GraphQL schema served at /api/connect/v1/graphql and used by the Probo employee portal and identity flows: sessions, memberships, invitations, profiles, notification preferences, SAML, SCIM and OAuth2'
  name: Probo Connect GraphQL API
  slug: probo-connect-graphql-api
- description: 'GraphQL schema behind the public Probo Compliance Portal (trust center): published frameworks, documents, subprocessors, NDAs, mailing-list subscriptions and privacy rights requests. Probo runs its ow'
  name: Probo Compliance Portal GraphQL API
  slug: probo-compliance-portal-graphql-api
- description: Small push-only JSON protocol used by the official probo-agent to enroll endpoints and report device posture (enroll, heartbeat, postures, unenroll). Documented so teams can implement agents for platf
  name: Probo Device Agent API
  slug: probo-device-agent-api
- description: Signed HTTPS webhook deliveries for third parties, users, obligations, rights requests, documents and tasks. Each delivery is an HMAC-SHA256 signed JSON envelope with at-least-once delivery and automa
  name: Probo Webhooks
  slug: probo-webhooks
artifact_total: 21
asyncapis:
- description: ''
  name: Probo Webhooks
  slug: probo-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/probo/plans/probo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/probo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/probo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/probo/asyncapi/probo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/probo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/probo/components/probo-components.yml
  title: ''
  type: Components
  url: components/probo-components.yml
- group: build
  href: https://artifacts.apis.io/probo/cli/probo-cli.yml
  title: ''
  type: CLI
  url: cli/probo-cli.yml
- group: operate
  href: https://artifacts.apis.io/probo/changelog/probo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/probo-changelog.yml
- group: design
  href: https://artifacts.apis.io/probo/conventions/probo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/probo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.probo.com
- group: auth
  href: https://artifacts.apis.io/probo/security/probo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/probo-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.probo.com/docs/deployment/infrastructure-security
- group: auth
  href: https://artifacts.apis.io/probo/authentication/probo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/probo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/probo/scopes/probo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/probo-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.probo.com/docs/developers/graphql
- group: design
  href: https://artifacts.apis.io/probo/lifecycle/probo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/probo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/probo/errors/probo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/probo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/probo/conformance/probo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/probo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/probo/llms/probo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probo-llms.txt
- group: agent
  href: https://artifacts.apis.io/probo/mcp/probo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/probo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/probo/well-known/probo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/probo-security.txt
- group: agent
  href: https://artifacts.apis.io/probo/well-known/probo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/probo-well-known.yml
- group: other
  href: https://artifacts.apis.io/probo/hosts/probo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/probo-hosts.yml
- group: build
  href: https://artifacts.apis.io/probo/integrations/probo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/probo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/probo/vendors/probo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/probo-vendors.yml
- group: build
  href: https://artifacts.apis.io/probo/packages/probo-packages.yml
  title: ''
  type: SDKs
  url: packages/probo-packages.yml
- group: build
  href: https://artifacts.apis.io/probo/packages/probo-packages.yml
  title: ''
  type: Packages
  url: packages/probo-packages.yml
- group: auth
  href: https://artifacts.apis.io/probo/security/probo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/probo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/probo/security/probo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.probo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.probo.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.probo.com/docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.probo.com/docs/developers/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.probo.com/docs/product/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.probo.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.probo.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getprobo
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/getprobo/probo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.probo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probo.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.probo.com/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/8qfdJYfvpY
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.probo.com
- group: other
  title: ''
  type: Subprocessors
  url: https://compliance.probo.com/en/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.probo.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.probo.com/pricing
created: '2026-12-23'
description: Probo is an open-source compliance platform (MIT licensed, backed by Y Combinator) for SOC 2, ISO 27001, ISO 42001, HIPAA, GDPR, NIS2 and DORA programs. It manages frameworks, controls, risks, evidence, documents and e-signatures, audits and findings, third-party risk, access reviews, privacy records, device posture, a compliance portal (trust center) and a cookie consent platform. Teams self-host it or use Probo Cloud in the EU or US, and automate it through a GraphQL API, a remote MCP server, the prb CLI, an n8n node, signed webhooks and packaged agent skills.
image: https://www.probo.com/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at us.probo.com over streamable HTTP requiring OAuth; 481 tools listed.
  name: Probo MCP Server
  slug: probo-mcp-server
modified: '2026-12-23'
name: Probo
nav: Providers
network: true
overview: 'Probo is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Security, GRC, and SOC 2.


  The Probo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Probo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Probo Plans Pricing
  plan_count: 3
  slug: probo-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Probo Rate Limits
  slug: probo-rate-limits
scopes:
- name: Probo Scopes
  scope_count: 50
  slug: probo-scopes
  summary_line: 50 scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    base: 57.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 46.9
    developer_ergonomics: 79.1
    discoverability: 90.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: unknown
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Probo Authentication
  slug: probo-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Probo Domain Security
  slug: probo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Probo Vulnerability Disclosure
  slug: probo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Probo Trust Center
  slug: probo-trust-center
  summary_line: ISO 27001 (2022), GDPR, HIPAA
skill_count: 6
skills:
- name: access-review
  slug: probo-access-review
  url: https://artifacts.apis.io/probo/skills/probo-access-review.md
- name: architecture-diagrams
  slug: probo-architecture-diagrams
  url: https://artifacts.apis.io/probo/skills/probo-architecture-diagrams.md
- name: compliance-portal-commitments
  slug: probo-compliance-portal-commitments
  url: https://artifacts.apis.io/probo/skills/probo-compliance-portal-commitments.md
- name: missing-signatures
  slug: probo-missing-signatures
  url: https://artifacts.apis.io/probo/skills/probo-missing-signatures.md
- name: open-source-compliance
  slug: probo-open-source-compliance
  url: https://artifacts.apis.io/probo/skills/probo-open-source-compliance.md
- name: using-prb
  slug: probo-using-prb
  url: https://artifacts.apis.io/probo/skills/probo-using-prb.md
slug: probo
tags:
- Company
- Compliance
- Security
- GRC
- SOC 2
- ISO 27001
- GDPR
- Open Source
- GraphQL
- MCP
- Trust Center
- Risk Management
website: https://www.probo.com/
---
