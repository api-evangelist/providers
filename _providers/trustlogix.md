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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the TrustLogix platform — manage data source accounts, data access policies (create / impact-preview / review / publish), data-source tags and associations, monitoring policies (v1 and v2
  name: TrustLogix REST API
  slug: trustlogix-rest-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.trustlogix.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trustlogix.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trustlogix.io/trustlogix-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trustlogix.io/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.trustlogix.io/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustlogix.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.trustlogix.io/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustlogix.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustlogix.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.trustlogix.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.trustlogix.io/release-notes
- group: operate
  href: https://artifacts.apis.io/trustlogix/changelog/trustlogix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustlogix-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trustlogix/authentication/trustlogix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustlogix-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustlogix/conventions/trustlogix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustlogix-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustlogix/errors/trustlogix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustlogix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustlogix/lifecycle/trustlogix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustlogix-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/trustlogix/mcp/trustlogix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustlogix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trustlogix/llms/trustlogix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustlogix-llms.txt
- group: design
  href: https://artifacts.apis.io/trustlogix/conformance/trustlogix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustlogix-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trustlogix.io/security-pledge
- group: auth
  href: https://artifacts.apis.io/trustlogix/security/trustlogix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trustlogix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trustlogix/security/trustlogix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustlogix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trustlogix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/trustlogix/privacy/trustlogix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trustlogix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trustlogix/compliance/trustlogix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trustlogix-compliance.yml
created: '2026-07-17'
description: TrustLogix is a data security and access governance platform that unifies data visibility, policy enforcement, and AI protection across cloud, on-premises, and hybrid data systems. It continuously detects inappropriate access, enforces least-privilege and attribute-based (ABAC) / role-based (RBAC) controls, and governs how users, service accounts, and AI agents reach sensitive data across platforms such as Snowflake, Databricks, Dremio, SQL Server, and Power BI. The platform includes Trust DSPM (data security posture management), Trust Access (data access governance with masking, row-access, and tag-based policies), and Trust AI — an agentic layer whose Guardian Agent and TrustAI MCP Server broker real-time policy decisions for registered AI agents. TrustLogix exposes a REST API for accounts, access policies, tags, monitoring policies, and users, plus SSO (Azure AD / Okta) with SCIM 2.0 provisioning.
image: https://cdn.prod.website-files.com/689aca9a00606d8ac05c62da/69004670671ad7cf11b7e5f3_TrustLogix-OpenGraph.jpg
layout: provider
mcp_servers:
- description: 'TrustLogix exposes the TrustAI Policy Engine to registered AI agents over the Model Context Protocol. The MCP URL is custom per agent (scoped to tenant and agent id). Securing a custom agent requires '
  name: TrustAI MCP Server
  slug: trustai-mcp-server
modified: '2026-07-21'
name: Trustlogix
nav: Providers
network: true
overview: 'Trustlogix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, Data Access Governance, Data Security Posture Management, and Access Control.


  Trustlogix''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 18 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 31.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 33.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trustlogix/trustlogix-2026-09-02T164423.png
security:
- kind: authentication
  name: Trustlogix Authentication
  slug: trustlogix-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Trustlogix Domain Security
  slug: trustlogix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trustlogix Trust Center
  slug: trustlogix-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Create and publish a data access policy
  slug: trustlogix-create-and-publish-access-policy
  url: https://artifacts.apis.io/trustlogix/skills/trustlogix-create-and-publish-access-policy.md
- name: Tag data source objects for tag-based governance
  slug: trustlogix-tag-data-source-objects
  url: https://artifacts.apis.io/trustlogix/skills/trustlogix-tag-data-source-objects.md
slug: trustlogix
tags:
- Company
- Data Security
- Data Access Governance
- Data Security Posture Management
- Access Control
- Snowflake
- Databricks
- AI Security
- MCP
- Authorization
- Compliance
website: https://www.trustlogix.io
---
