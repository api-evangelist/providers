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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Yivi Agentic Access
  operation_count: 34
  slug: yivi-agentic-access
  summary_line: 34 operations · 13 acting
api_count: 2
apis:
- description: Remote MCP server on docs.yivi.app offering documentation search and page retrieval tools.
  name: Yivi Documentation MCP Server
  slug: yivi-docs-mcp
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Demo Issuance API from Yivi — 2 operation(s) for demo issuance.
  name: Yivi Demo Issuance API
  slug: yivi-demo-issuance-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Environments API from Yivi — 1 operation(s) for environments.
  name: Yivi Environments API
  slug: yivi-environments-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Logout API from Yivi — 1 operation(s) for logout.
  name: Yivi Logout API
  slug: yivi-logout-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Organizations API from Yivi — 11 operation(s) for organizations.
  name: Yivi Organizations API
  slug: yivi-organizations-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Profile API from Yivi — 1 operation(s) for profile.
  name: Yivi Profile API
  slug: yivi-profile-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Refreshtoken API from Yivi — 1 operation(s) for refreshtoken.
  name: Yivi Refreshtoken API
  slug: yivi-refreshtoken-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Session API from Yivi — 1 operation(s) for session.
  name: Yivi Session API
  slug: yivi-session-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Token API from Yivi — 1 operation(s) for token.
  name: Yivi Token API
  slug: yivi-token-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Trust Models API from Yivi — 2 operation(s) for trust models.
  name: Yivi Trust Models API
  slug: yivi-trust-models-api
- baseURL: https://api.yivi.app/
  baseurl_source: declared
  description: The Yivi API from Yivi — 11 operation(s) for yivi.
  name: Yivi Yivi API
  slug: yivi-yivi-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/yivi/capabilities/yivi-capability-edges.yml
  title: Yivi Business Capability Map
  type: CapabilityMap
  url: capabilities/yivi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yivi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yivi/conventions/yivi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yivi-conventions.yml
- group: build
  href: https://artifacts.apis.io/yivi/mcp/yivi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/yivi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yivi/agentic-access/yivi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yivi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yivi/rules/yivi-rules.yml
  title: ''
  type: Spectral
  url: rules/yivi-rules.yml
- group: design
  href: https://artifacts.apis.io/yivi/vocabulary/yivi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yivi-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/yivi/cli/yivi-cli.yml
  title: ''
  type: CLI
  url: cli/yivi-cli.yml
- group: design
  href: https://artifacts.apis.io/yivi/errors/yivi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yivi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yivi/conformance/yivi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yivi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/yivi/well-known/yivi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yivi-security.txt
- group: agent
  href: https://artifacts.apis.io/yivi/well-known/yivi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yivi-well-known.yml
- group: other
  href: https://artifacts.apis.io/yivi/hosts/yivi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yivi-hosts.yml
- group: build
  href: https://artifacts.apis.io/yivi/packages/yivi-packages.yml
  title: ''
  type: SDKs
  url: packages/yivi-packages.yml
- group: build
  href: https://artifacts.apis.io/yivi/packages/yivi-packages.yml
  title: ''
  type: Packages
  url: packages/yivi-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://yivi.app/en/tags/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://yivi.app/en/tags/pricing/
- group: auth
  href: https://artifacts.apis.io/yivi/authentication/yivi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yivi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yivi/security/yivi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yivi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yivi/security/yivi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yivi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yivi.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.yivi.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yivi.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yivi.app/getting-started
- group: company
  title: ''
  type: Blog
  url: https://yivi.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/privacybydesign
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yivi.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yivi.app/terms_of_use
- group: operate
  title: ''
  type: StatusPage
  url: https://yivi.app/status/
- group: start
  title: ''
  type: SignUp
  url: https://portal.yivi.app/organizations/register
created: '2026-11-24'
description: Yivi (formerly IRMA, maintained by Caesar Groep / Privacy by Design Foundation) is a privacy-friendly digital identity wallet app for passwordless login, selective disclosure of verified attributes and proving who you are. The Yivi Portal API (api.yivi.app) lets organizations register as relying parties and attestation providers, manage maintainers, usage keys and trust models, and the open-source irmago server and yivi-frontend JavaScript packages integrate Yivi sessions into websites.
image: https://yivi.app/img/yivi-socials-default.png
layout: provider
mcp_servers:
- description: Remote MCP server on the Yivi documentation host exposing documentation search and retrieval tools (not the Yivi Portal API). tools/list answered anonymously with HTTP 200 on 2026-11-24.
  name: Yivi documentation MCP server
  slug: yivi-documentation-mcp-server
modified: '2026-11-24'
name: Yivi
nav: Providers
network: true
overview: 'Yivi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Demo Issuance API, Environments API, Logout API, and 8 more. Tagged areas include Company, Digital Identity, Identity Wallet, Privacy, and Authentication.


  The Yivi catalog on APIs.io includes 1 Spectral governance ruleset.


  Yivi''s developer surface includes CLI, pricing, authentication, documentation, getting-started guide, engineering blog, signup flow, and 23 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Yivi API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: yivi-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 52.9
    discoverability: 78.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Yivi Authentication
  slug: yivi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Yivi Domain Security
  slug: yivi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Yivi Vulnerability Disclosure
  slug: yivi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: yivi-manage-relying-party
  slug: yivi-manage-relying-party
  url: https://artifacts.apis.io/yivi/skills/yivi-manage-relying-party.md
slug: yivi
tags:
- Company
- Digital Identity
- Identity Wallet
- Privacy
- Authentication
- Verifiable Credentials
- Self-Sovereign Identity
website: https://yivi.app/
---
