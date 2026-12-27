---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Egnyte Agentic Access
  operation_count: 14
  slug: egnyte-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://{domain}.egnyte.com/pubapi
  baseurl_source: declared
  description: The Groups API from Egnyte — 1 operation(s) for groups.
  name: Egnyte Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups
    question: Which groups exist in my Egnyte tenant?
  - id: createGroup
    intent: Create a group
    question: How do I create a new user group?
  phrasing_ops: 2
  slug: egnyte-groups-api
- baseURL: https://{domain}.egnyte.com/pubapi
  baseurl_source: declared
  description: The Links API from Egnyte — 1 operation(s) for links.
  name: Egnyte Links API
  phrasing_intents:
  - id: createLink
    intent: Create a shared link to a file or folder
    question: How do I share a file or folder with a link anyone can open?
  phrasing_ops: 1
  slug: egnyte-links-api
- baseURL: https://{domain}.egnyte.com/pubapi
  baseurl_source: declared
  description: The Permissions API from Egnyte — 1 operation(s) for permissions.
  name: Egnyte Permissions API
  phrasing_intents:
  - id: listPermissions
    intent: List the permissions on a folder
    question: Who has access to a particular folder and what can they do?
  phrasing_ops: 1
  slug: egnyte-permissions-api
- baseURL: https://{domain}.egnyte.com/pubapi
  baseurl_source: declared
  description: The Users API from Egnyte — 2 operation(s) for users.
  name: Egnyte Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my Egnyte tenant?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my tenant?
  - id: getUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's details?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my tenant?
  phrasing_ops: 5
  slug: egnyte-users-api
- baseURL: https://{domain}.egnyte.com/pubapi
  baseurl_source: declared
  description: The Filesystem API from Egnyte — 2 operation(s) for filesystem.
  name: Egnyte Filesystem API
  phrasing_intents:
  - id: getFolderOrFileMetadata
    intent: List folder contents or get file metadata
    question: How do I see what's inside a folder or get metadata for a file?
  - id: createFolderOrMove
    intent: Create a folder or copy/move a file
    question: How do I create a new folder in my Egnyte account?
  - id: deleteFileOrFolder
    intent: Delete a file or folder
    question: How do I delete a file or folder?
  - id: downloadFile
    intent: Download file content
    question: How do I download the content of a file?
  - id: uploadFile
    intent: Upload file content
    question: How do I upload a file to my Egnyte account?
  phrasing_ops: 5
  slug: egnyte-filesystem-api
artifact_total: 17
collections:
- collection_type: open
  name: Egnyte Public File System API
  slug: open-egnyte-file-system-api
- collection_type: open
  name: Egnyte Public File System Groups API
  slug: open-egnyte-groups-api
- collection_type: open
  name: Egnyte Public File System Links API
  slug: open-egnyte-links-api
- collection_type: open
  name: Egnyte Public File System Permissions API
  slug: open-egnyte-permissions-api
- collection_type: open
  name: Egnyte Public File System Users API
  slug: open-egnyte-users-api
- collection_type: open
  name: Egnyte Public API
  slug: open-egnyte
common:
- group: other
  href: https://artifacts.apis.io/egnyte/capabilities/egnyte-capability-edges.yml
  title: Egnyte Business Capability Map
  type: CapabilityMap
  url: capabilities/egnyte-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/egnyte/agentic-access/egnyte-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/egnyte-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/egnyte/security/egnyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egnyte-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/egnyte/authentication/egnyte-authentication.yml
  title: ''
  type: Authentication
  url: authentication/egnyte-authentication.yml
- group: auth
  href: https://artifacts.apis.io/egnyte/scopes/egnyte-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/egnyte-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.egnyte.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.egnyte.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.egnyte.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.egnyte.com/docs/read/Public_API_Authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.egnyte.com/docs/read/getting_started
- group: other
  title: ''
  type: API Explorer
  url: https://developers.egnyte.com/io-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.egnyte.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://developers.egnyte.com/member/register
- group: start
  title: ''
  type: Login
  url: https://developers.egnyte.com/member/login
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.egnyte.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.egnyte.com/
- group: company
  title: ''
  type: Blog
  url: https://www.egnyte.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.egnyte.com/corp/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.egnyte.com/corp/legal/end-user-license-agreement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/egnyte
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/egnyte/python-egnyte
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/egnyte
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/egnyte
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/egnyte/egnyte-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.egnyte.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/egnyte/egnyte-for-ai
created: '2026-05-11'
description: Egnyte is an enterprise content collaboration and file sharing platform that provides secure cloud and hybrid file storage, document collaboration, governance, and data security controls for regulated industries. Egnyte's Public API exposes the file system, users, groups, permissions, audit reporting, links, and workflow capabilities so partners and customers can build custom integrations. Authentication is handled via OAuth 2.0 (Authorization Code, Implicit, Resource Owner, and Refresh Token flows) scoped per API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/egnyte.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Egnyte
nav: Providers
network: true
overview: 'Egnyte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Groups API, Links API, Permissions API, and 2 more. Tagged areas include File Sharing, Content Collaboration, Enterprise Storage, Document Management, and Governance.


  The Egnyte catalog on APIs.io includes 1 Spectral governance ruleset.


  Egnyte''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, engineering blog, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Egnyte API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: egnyte-rules
scopes:
- name: Egnyte Scopes
  scope_count: 6
  slug: egnyte-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 38.8
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/egnyte/egnyte-2026-06-20T180523.png
security:
- kind: authentication
  name: Egnyte Authentication
  slug: egnyte-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Egnyte Domain Security
  slug: egnyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: egnyte
tags:
- File Sharing
- Content Collaboration
- Enterprise Storage
- Document Management
- Governance
- Data Security
website: https://www.egnyte.com
---
