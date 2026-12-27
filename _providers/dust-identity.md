---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 1
  name: Dust Identity Agentic Access
  operation_count: 266
  slug: dust-identity-agentic-access
  summary_line: 266 operations · 152 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The DUST account service — organizations, users, sessions, Service Accounts and OpenID Connect. Issues the short-lived JWTs the DUST API consumes, via an API-key exchange (GET /api/auth/token with x-a
  name: DUST AuthD
  slug: dust-authd
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  conformant_ops: 0
  description: Authentication and authorization
  name: Dust Identity Auth API
  slug: dust-identity-auth-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Unordered teams of threads
  name: Dust Identity Bundles API
  slug: dust-identity-bundles-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Create and manage certificate form designs
  name: Dust Identity Certificate Forms API
  slug: dust-identity-certificate-forms-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Generate, list, and void certificates
  name: Dust Identity Certificates API
  slug: dust-identity-certificates-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Connections (team links) between Teams; they gate sharing and shipments
  name: Dust Identity Connections API
  slug: dust-identity-connections-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Work with system events
  name: Dust Identity Events API
  slug: dust-identity-events-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: The Fabric API from Dust Identity — 25 operation(s) for fabric.
  name: Dust Identity Fabric API
  slug: dust-identity-fabric-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Upload and manage files
  name: Dust Identity Files API
  slug: dust-identity-files-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Organization and team metrics.
  name: Dust Identity Metrics API
  slug: dust-identity-metrics-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage user notifications.
  name: Dust Identity Notifications API
  slug: dust-identity-notifications-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Org-admin management of teams and memberships
  name: Dust Identity Org Admin API
  slug: dust-identity-org-admin-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage organizations and their members.
  name: Dust Identity Organizations API
  slug: dust-identity-organizations-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: The Sharing API from Dust Identity — 4 operation(s) for sharing.
  name: Dust Identity Sharing API
  slug: dust-identity-sharing-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: The Slices API from Dust Identity — 3 operation(s) for slices.
  name: Dust Identity Slices API
  slug: dust-identity-slices-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  conformant_ops: 3
  description: Health and status checks
  name: Dust Identity System API
  slug: dust-identity-system-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage identifiers and their metadata
  name: Dust Identity Tags API
  slug: dust-identity-tags-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage user teams and permissions
  name: Dust Identity Teams API
  slug: dust-identity-teams-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage thread templates
  name: Dust Identity Templates API
  slug: dust-identity-templates-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Link threads with relations
  name: Dust Identity Thread Links API
  slug: dust-identity-thread-links-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: The ways threads can be linked
  name: Dust Identity Thread Relations API
  slug: dust-identity-thread-relations-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Create and manage threads
  name: Dust Identity Threads API
  slug: dust-identity-threads-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Transfer ownership of threads across organizations
  name: Dust Identity Transfers API
  slug: dust-identity-transfers-api
- baseURL: https://apid.dustid.io
  baseurl_source: declared
  description: Manage user accounts and profiles
  name: Dust Identity Users API
  slug: dust-identity-users-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: Enroll physical Labels and organize them into Reels
  name: Dust Identity Composite Tags API
  slug: dust-identity-composite-tags-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: Query thread data fields (Field Search support surfaces)
  name: Dust Identity Fields API
  slug: dust-identity-fields-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: Author reusable public page layouts and freeze them as immutable Design Versions
  name: Dust Identity Public Page Designs API
  slug: dust-identity-public-page-designs-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: Reserve, bind, and resolve public product pages
  name: Dust Identity Public Pages API
  slug: dust-identity-public-pages-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: 'Compare an identifier''s current scan against the reference captured when it was bound, and record what a person concluded. The platform reports measurements only — it never states, scores, or implies '
  name: Dust Identity Tamper API
  slug: dust-identity-tamper-api
- baseURL: https://authd.dustid.io
  baseurl_source: declared
  description: Reserve and manage stable redirect links
  name: Dust Identity Vlinks API
  slug: dust-identity-vlinks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Dust Identity Events
  slug: dust-identity-events
collections:
- collection_type: open
  name: DUST API
  slug: open-dust-identity-apid
common:
- group: agent
  href: https://artifacts.apis.io/dust-identity/agentic-access/dust-identity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dust-identity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dust-identity/security/dust-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dust-identity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dust-identity/authentication/dust-identity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dust-identity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dustidentity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dustid.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dustid.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dustid.io/reference/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dustid.io/api/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.dustidentity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.dustidentity.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://dice.dustid.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dustidentity.com/legal-pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dustidentity.com/legal-pages/privacy-policy
- group: agent
  href: https://artifacts.apis.io/dust-identity/llms/dust-identity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dust-identity-llms.txt
- group: agent
  href: https://artifacts.apis.io/dust-identity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dust-identity/packages/dust-identity-packages.yml
  title: ''
  type: Packages
  url: packages/dust-identity-packages.yml
- group: build
  href: https://artifacts.apis.io/dust-identity/packages/dust-identity-packages.yml
  title: ''
  type: SDKs
  url: packages/dust-identity-packages.yml
- group: agent
  href: https://artifacts.apis.io/dust-identity/well-known/dust-identity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dust-identity-well-known.yml
- group: design
  href: https://artifacts.apis.io/dust-identity/conventions/dust-identity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dust-identity-conventions.yml
- group: design
  href: https://artifacts.apis.io/dust-identity/errors/dust-identity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dust-identity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dust-identity/lifecycle/dust-identity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dust-identity-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dustid.io/api/compatibility/
- group: auth
  href: https://artifacts.apis.io/dust-identity/scopes/dust-identity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dust-identity-scopes.yml
- group: other
  href: https://artifacts.apis.io/dust-identity/well-known/dust-identity-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/dust-identity-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/dust-identity/conformance/dust-identity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dust-identity-conformance.yml
- group: design
  href: https://artifacts.apis.io/dust-identity/data-model/dust-identity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dust-identity-data-model.yml
- group: design
  href: https://artifacts.apis.io/dust-identity/components/dust-identity-components.yml
  title: ''
  type: Components
  url: components/dust-identity-components.yml
- group: other
  href: https://artifacts.apis.io/dust-identity/overlays/dust-identity-apid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dust-identity-apid-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/dust-identity/plans/dust-identity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dust-identity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dust-identity/rate-limits/dust-identity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dust-identity-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/dust-identity/skills/dust-identity-dice-api-integration.md
  title: ''
  type: AgentSkill
  url: skills/dust-identity-dice-api-integration.md
- group: agent
  href: https://artifacts.apis.io/dust-identity/skills/dust-identity-dust-go-connect-integration.md
  title: ''
  type: AgentSkill
  url: skills/dust-identity-dust-go-connect-integration.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dustid
- group: build
  href: https://artifacts.apis.io/dust-identity/examples/dust-identity-examples.yml
  title: ''
  type: Examples
  url: examples/dust-identity-examples.yml
- group: operate
  href: https://artifacts.apis.io/dust-identity/deprecation/dust-identity-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dust-identity-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dust-identity/terms/dust-identity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dust-identity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dust-identity/privacy/dust-identity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dust-identity-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/dust-identity/ai-preferences/dust-identity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dust-identity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dust-identity/data-license/dust-identity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dust-identity-data-license.yml
created: '2026-08-12'
description: 'DUST Identity (Newton, Massachusetts; founded 2018 as an MIT spinout) binds physical objects to trusted digital records using the Diamond Unclonable Security Tag — an applied coating of engineered nano-diamonds in a polymer matrix that forms an unclonable optical fingerprint. The DUST Platform (DICE) tracks each marked item as a "Thread": a digital record carrying typed fields, files, physical identifiers (DUST, QR, barcode, Data Matrix, NFC), an immutable event history, and Fabric lineage across slices, shipments and organization boundaries. It is used for aerospace and defense raw-material traceability, secure electronics, certified-pre-owned authentication, return-fraud detection, security labeling and high-value asset identity. The company publishes a public OpenAPI 3.1 contract for the DUST API (apid) covering 177 operations, a Starlight documentation site, llms.txt, and two provider-authored agent skills.'
finops:
- has_sources: true
  method: derived
  name: Dust Identity Finops
  primary_unit: ''
  service_category: ''
  slug: dust-identity-finops
  template: true
image: https://cdn.prod.website-files.com/696a1cb647f26194e423aba4/6980a035011540d3493bf124_Webclip%20Dust%20Identity.png
layout: provider
modified: '2026-08-12'
name: Dust Identity
nav: Providers
network: true
overview: 'Dust Identity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Auth API, Bundles API, Certificate Forms API, and 27 more. Tagged areas include Authentication, Identity, Supply Chain, Traceability, and Provenance.


  The Dust Identity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dust Identity''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 32 more developer resources.'
plans:
- name: Dust Identity Plans Pricing
  plan_count: 0
  slug: dust-identity-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Dust Identity Rate Limits
  slug: dust-identity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Dust Identity API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 11
  slug: dust-identity-rules
scopes:
- name: Dust Identity Scopes
  scope_count: 6
  slug: dust-identity-scopes
  summary_line: 6 scopes · authorizationCode/refreshToken/clientCredentials
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 65.9
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/dust-identity/dust-identity-2026-08-17T080906.png
security:
- kind: authentication
  name: Dust Identity Authentication
  slug: dust-identity-authentication
  summary_line: http/oauth2/openIdConnect/apiKey · 4 schemes
- kind: domain-security
  name: Dust Identity Domain Security
  slug: dust-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: dice-api-integration
  slug: dust-identity-dice-api-integration
  url: https://artifacts.apis.io/dust-identity/skills/dust-identity-dice-api-integration.md
- name: dust-go-connect-integration
  slug: dust-identity-dust-go-connect-integration
  url: https://artifacts.apis.io/dust-identity/skills/dust-identity-dust-go-connect-integration.md
slug: dust-identity
tags:
- Authentication
- Identity
- Supply Chain
- Traceability
- Provenance
- Anti-Counterfeiting
- Asset Tracking
- Aerospace and Defense
- Manufacturing
- Security
website: https://www.dustidentity.com/
---
