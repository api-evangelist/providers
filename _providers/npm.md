---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: npm Agentic Access
  operation_count: 47
  slug: npm-agentic-access
  summary_line: 47 operations · 25 acting
api_count: 3
apis:
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  conformant_ops: 1
  description: The npm Registry API provides programmatic access to the npm package registry, the largest software registry in the world hosting over two million JavaScript packages. Developers can query package met
  name: npm Registry API
  phrasing_intents:
  - id: getRegistryMetadata
    intent: Get metadata about the npm registry
    question: How many documents and how much storage does the npm registry have?
  phrasing_ops: 1
  slug: registry
- baseURL: https://registry.npmjs.org
  baseurl_source: spec
  description: The npm Hooks API allows developers to subscribe to notifications about changes in the npm registry. Hooks send HTTP POST payloads to a configured URI whenever a package is changed, enabling developer
  name: npm Hooks API
  phrasing_intents:
  - id: listHooks
    intent: List my webhook subscriptions
    question: Which webhooks have I subscribed to on npm?
  - id: createHook
    intent: Subscribe a webhook to package changes
    question: How do I get notified when a package I watch is updated?
  - id: getHook
    intent: Get a webhook subscription
    question: What endpoint and secret does one of my webhooks use?
  - id: updateHook
    intent: Change a webhook's endpoint or secret
    question: How do I rotate the secret on an existing webhook?
  - id: deleteHook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving deliveries?
  phrasing_ops: 5
  slug: hooks
- description: 'The npm CLI is the official command-line interface for the npm package manager, providing developers with tools to install, publish, and manage JavaScript packages and their dependencies. It supports '
  name: npm CLI
  slug: cli
- description: npm Provenance provides supply chain security for JavaScript packages by establishing a verifiable link between a published package and its source code repository and build environment. When a package
  name: npm Provenance
  slug: provenance
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: Package tarball downloads.
  name: npm Downloads API
  phrasing_intents:
  - id: downloadPackageTarball
    intent: Download a package tarball
    question: How does npm download a package's tarball during install?
  phrasing_ops: 1
  slug: npm-downloads-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  conformant_ops: 2
  description: Package metadata retrieval, including full packuments and version-specific documents.
  name: npm Packages API
  phrasing_intents:
  - id: getPackageVersionStatus
    intent: Check the lifecycle status of a package version
    question: Is a specific version of my package still in validation or awaiting approval?
  - id: getPackageDocument
    intent: Get a package's full packument
    question: Where can I read the full packument for a package, including all versions and maintainers?
  - id: getPackageVersion
    intent: Get metadata for one package version
    question: What dependencies and scripts does a specific version of a package have?
  phrasing_ops: 3
  slug: npm-packages-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: Full-text search across the npm registry with weighted scoring.
  name: npm Search API
  phrasing_intents:
  - id: getsearch
    intent: Search the npm registry for packages
    question: How do I find a package by name in the npm registry?
  phrasing_ops: 1
  slug: npm-search-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: Configure trusted publisher settings for packages to enable OIDC token exchange from CI/CD providers without long-lived npm tokens.
  name: npm Trusted Publishers API
  phrasing_intents:
  - id: listTrustedPublishers
    intent: List trusted publishers for a package
    question: Which CI/CD providers are trusted to publish a package?
  - id: addTrustedPublisher
    intent: Trust a CI/CD provider to publish a package
    question: How do I let GitHub Actions publish a package without a long-lived token?
  - id: removeTrustedPublisher
    intent: Remove a trusted publisher from a package
    question: How do I stop a CI/CD provider from publishing a package?
  phrasing_ops: 3
  slug: npm-trusted-publishers-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  conformant_ops: 0
  description: The Access API from npm — 5 operation(s) for access.
  name: npm Access API
  phrasing_intents:
  - id: getTeamPackageGrants
    intent: List a team's package access
    question: Which packages does a team have access to in my org?
  - id: createTeamPackageGrant
    intent: Grant a team access to a package
    question: How do I give a team access to a private package?
  - id: deleteTeamPackageGrant
    intent: Revoke a team's package access
    question: How do I remove a team's access to a package?
  - id: getOrgPackages
    intent: List packages and access levels for an org
    question: Which packages does an npm org have access to, and at what level?
  - id: getPackageCollaborators
    intent: List a package's collaborators
    question: Who has access to a package and with what permissions?
  - id: getPackageVisibility
    intent: Check a package's visibility
    question: Is a package public or private?
  - id: setPackageAccess
    intent: Set a package's visibility and 2FA policy
    question: How do I make a package private?
  phrasing_ops: 7
  slug: npm-access-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: The Audit API from npm — 1 operation(s) for audit.
  name: npm Audit API
  phrasing_intents:
  - id: bulkAudit
    intent: Get security advisories for packages
    question: Which known security vulnerabilities affect the packages in my project?
  phrasing_ops: 1
  slug: npm-audit-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: The Org API from npm — 2 operation(s) for org.
  name: npm Org API
  phrasing_intents:
  - id: getOrgMembership
    intent: List users and roles in an org
    question: Who are the members of my npm organization and what roles do they have?
  - id: changeOrgMembership
    intent: Add or change a user's role in an org
    question: How do I invite a new person to my organization?
  - id: deleteOrgMembership
    intent: Remove a user from an org
    question: How do I remove someone from my organization?
  - id: getScopeTeams
    intent: List teams in an org
    question: What teams exist in my organization?
  phrasing_ops: 4
  slug: npm-org-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: The Publish API from npm — 1 operation(s) for publish.
  name: npm Publish API
  phrasing_intents:
  - id: publish
    intent: Publish a new package version to the registry
    question: How do I publish a new version of a package to npm?
  phrasing_ops: 1
  slug: npm-publish-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: The Stage API from npm — 5 operation(s) for stage.
  name: npm Stage API
  phrasing_intents:
  - id: getStageItems
    intent: List staged package versions
    question: Which package versions are waiting on review in my staging queue?
  - id: stagePackageVersion
    intent: Submit a package version for maintainer review
    question: How do I stage a new version of my package for my team to review?
  - id: getStagePackageVersion
    intent: Get a staged package version
    question: What metadata is stored for a package version in staging?
  - id: deleteStagePackageVersion
    intent: Delete a staged package version
    question: How do I remove a package version from review before it's approved?
  - id: approveStagePackageVersion
    intent: Approve a staged package version
    question: How do I publish a package version that's waiting in staging?
  - id: getStagePackageTarball
    intent: Download a staged package tarball
    question: Can I download the package tarball from staging before approving it?
  phrasing_ops: 6
  slug: npm-stage-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: The Team API from npm — 3 operation(s) for team.
  name: npm Team API
  phrasing_intents:
  - id: putScopeTeam
    intent: Create a team in an organization
    question: How do I create a new team inside an npm organization?
  - id: deleteTeam
    intent: Delete a team from an organization
    question: How do I remove a team from an organization?
  - id: getTeamMembership
    intent: List the users in a team
    question: Who are the members of a particular team in my organization?
  - id: createTeamMembership
    intent: Add a user to a team
    question: How do I add a user to an existing team?
  - id: deleteTeamMembership
    intent: Remove a user from a team
    question: How do I take a user off a team?
  phrasing_ops: 5
  slug: npm-team-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: Trust-related endpoints for managing package trust and security settings.
  name: npm Trust API
  phrasing_intents:
  - id: getTrustedPublishers
    intent: List trusted publishers for a package
    question: Which CI/CD services are trusted to publish my package?
  - id: configureTrustedPublisher
    intent: Trust a CI service to publish a package
    question: How do I let GitHub Actions publish to my npm package without long-lived tokens?
  - id: deleteTrustedPublisher
    intent: Remove a trusted publisher configuration
    question: How do I revoke a CI/CD service's trusted publisher access?
  phrasing_ops: 3
  slug: npm-trust-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: OpenID Connect token exchange for trusted publishing. Exchange OIDC identity tokens from supported CI/CD providers for short-lived npm registry access tokens.
  name: npm OIDC API
  phrasing_intents:
  - id: exchangeOidcToken
    intent: Exchange an OIDC token for an npm token
    question: How does a CI/CD provider get an npm token from its OIDC identity token?
  - id: exchangeOidcToken
    intent: Exchange an OIDC id_token for an npm token
    question: Can I exchange an OIDC id_token for an npm token for a specific package?
  phrasing_ops: 2
  slug: npm-oidc-api
- baseURL: https://registry.npmjs.org
  baseurl_source: declared
  description: Manage npm access tokens for authentication. Create, list, and delete tokens with customizable permissions and restrictions.
  name: npm Tokens API
  phrasing_intents:
  - id: listTokens
    intent: List my npm access tokens
    question: Which npm access tokens have I created?
  - id: createToken
    intent: Create an npm access token
    question: How do I generate a short-lived npm token for CI/CD?
  - id: deleteToken
    intent: Delete an npm token by its ID
    question: How do I revoke an npm token using its UUID?
  - id: deleteToken
    intent: Revoke an npm access token by UUID or npm_ value
    question: How do I permanently revoke an npm access token I no longer need?
  phrasing_ops: 4
  slug: npm-tokens-api
artifact_total: 82
asyncapis:
- description: The npm Hooks event system delivers HTTP POST payloads to subscriber endpoints whenever changes occur in the npm registry. Hooks can be configured to watch for changes to individual packages, all pack
  name: npm Hooks Events
  slug: npm-hooks-asyncapi
collections:
- collection_type: postman
  name: npm Hooks Downloads API
  slug: postman-npm-downloads-api
- collection_type: postman
  name: npm Downloads Hooks API
  slug: postman-npm-hooks-api
- collection_type: postman
  name: npm Hooks Downloads OIDC API
  slug: postman-npm-oidc-api
- collection_type: postman
  name: npm Hooks Downloads Packages API
  slug: postman-npm-packages-api
- collection_type: postman
  name: npm Hooks Downloads Registry API
  slug: postman-npm-registry-api
- collection_type: postman
  name: npm Hooks Downloads Search API
  slug: postman-npm-search-api
- collection_type: postman
  name: npm Hooks Downloads Tokens API
  slug: postman-npm-tokens-api
- collection_type: postman
  name: npm Hooks Downloads Trusted Publishers API
  slug: postman-npm-trusted-publishers-api
- collection_type: open
  name: npm Hooks Downloads API
  slug: open-npm-downloads-api
- collection_type: open
  name: npm Downloads Hooks API
  slug: open-npm-hooks-api
- collection_type: open
  name: npm Hooks Downloads OIDC API
  slug: open-npm-oidc-api
- collection_type: open
  name: npm Hooks Downloads Packages API
  slug: open-npm-packages-api
- collection_type: open
  name: npm Public API
  slug: open-npm-public-api
- collection_type: open
  name: npm Hooks Downloads Registry API
  slug: open-npm-registry-api
- collection_type: open
  name: npm Hooks Downloads Search API
  slug: open-npm-search-api
- collection_type: open
  name: npm Hooks Downloads Tokens API
  slug: open-npm-tokens-api
- collection_type: open
  name: npm Hooks Downloads Trusted Publishers API
  slug: open-npm-trusted-publishers-api
common:
- group: agent
  href: https://artifacts.apis.io/npm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/npm/overlays/npm-registry-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/npm-registry-reference-overlay.yaml
- group: design
  href: https://artifacts.apis.io/npm/rules/npm-rules.yml
  title: ''
  type: Spectral
  url: rules/npm-rules.yml
- group: design
  href: https://artifacts.apis.io/npm/rules/npm-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/npm-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/npm/rules/npm-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/npm-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/npm/json-ld/npm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/npm-context.jsonld
- group: design
  href: https://artifacts.apis.io/npm/vocabulary/npm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/npm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/npm/data-model/npm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/npm-data-model.yml
- group: build
  href: https://artifacts.apis.io/npm/cli/npm-cli.yml
  title: ''
  type: CLI
  url: cli/npm-cli.yml
- group: operate
  href: https://artifacts.apis.io/npm/changelog/npm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/npm-changelog.yml
- group: design
  href: https://artifacts.apis.io/npm/conventions/npm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/npm-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.npmjs.org/deprecating-and-undeprecating-packages-or-package-versions
- group: design
  href: https://artifacts.apis.io/npm/lifecycle/npm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/npm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/npm/errors/npm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/npm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/npm/conformance/npm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/npm-conformance.yml
- group: auth
  href: https://artifacts.apis.io/npm/well-known/npm-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/npm-status-security.txt
- group: agent
  href: https://artifacts.apis.io/npm/well-known/npm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/npm-well-known.yml
- group: other
  href: https://artifacts.apis.io/npm/hosts/npm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/npm-hosts.yml
- group: other
  href: https://artifacts.apis.io/npm/vendors/npm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/npm-vendors.yml
- group: build
  href: https://artifacts.apis.io/npm/packages/npm-packages.yml
  title: ''
  type: SDKs
  url: packages/npm-packages.yml
- group: build
  href: https://artifacts.apis.io/npm/packages/npm-packages.yml
  title: ''
  type: Packages
  url: packages/npm-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.npmjs.org/getting-started
- group: commercial
  href: https://artifacts.apis.io/npm/plans/npm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/npm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/npm/rate-limits/npm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/npm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/npm/finops/npm-finops.yml
  title: ''
  type: FinOps
  url: finops/npm-finops.yml
- group: other
  href: https://artifacts.apis.io/npm/capabilities/npm-capability-edges.yml
  title: npm Business Capability Map
  type: CapabilityMap
  url: capabilities/npm-capability-edges.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/npm/cli/blob/latest/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/npm/cli/blob/latest/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/npm/cli/blob/latest/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/npm/overview
- group: agent
  href: https://artifacts.apis.io/npm/agentic-access/npm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/npm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/npm/security/npm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/npm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/npm/security/npm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/npm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/npm/authentication/npm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/npm-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/npm-inc-
- group: start
  title: npm Portal
  type: Portal
  url: https://www.npmjs.com/
- group: docs
  title: npm Documentation
  type: Documentation
  url: https://docs.npmjs.com/
- group: company
  title: npm Blog
  type: Blog
  url: https://blog.npmjs.org/
- group: start
  title: Login
  type: Login
  url: https://www.npmjs.com/login
- group: operate
  title: Support
  type: Support
  url: https://www.npmjs.com/support
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://docs.npmjs.com/policies/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://docs.npmjs.com/policies/terms
- group: company
  title: Website
  type: Website
  url: https://www.npmjs.com/
- group: build
  title: GitHub Organization
  type: GitHubOrg
  url: https://github.com/npm
- group: operate
  title: Status
  type: StatusPage
  url: https://status.npmjs.org/
- group: other
  href: https://artifacts.apis.io/npm/privacy/npm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/npm-privacy-policy.yml
created: '2026-03-20'
description: npm is the world's largest software registry, hosting over two million JavaScript packages for the Node.js ecosystem. Their developer platform provides APIs for searching and retrieving package metadata, managing access tokens, subscribing to registry event webhooks, and publishing packages with supply chain provenance verification.
finops:
- has_sources: true
  method: generated
  name: npm Finops
  primary_unit: seat
  service_category: Developer Tools / Package Registry
  slug: npm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/npm.png
json_schemas:
- name: Distribution
  property_count: 6
  slug: npm-distribution
- name: Error
  property_count: 2
  slug: npm-error
- name: npm Hook Event Payload
  property_count: 8
  slug: npm-hook-event
- name: Hook
  property_count: 10
  slug: npm-hook
- name: HookCreateRequest
  property_count: 4
  slug: npm-hookcreaterequest
- name: HookUpdateRequest
  property_count: 2
  slug: npm-hookupdaterequest
- name: OidcConfigsCreate
  property_count: 0
  slug: npm-oidc-configs-create
- name: OidcConfigs
  property_count: 0
  slug: npm-oidc-configs
- name: PackageDocument
  property_count: 16
  slug: npm-package-document
- name: npm Package Document
  property_count: 17
  slug: npm-package
- name: PackageVersion
  property_count: 19
  slug: npm-package-version
- name: PackageVersionStatus
  property_count: 3
  slug: npm-package-version-status
- name: PackageDocument
  property_count: 16
  slug: npm-packagedocument
- name: PackageVersion
  property_count: 19
  slug: npm-packageversion
- name: Person
  property_count: 3
  slug: npm-person
- name: RegistryMetadata
  property_count: 11
  slug: npm-registrymetadata
- name: Repository
  property_count: 2
  slug: npm-repository
- name: SearchResults
  property_count: 3
  slug: npm-search-results
- name: SearchResultItem
  property_count: 3
  slug: npm-searchresultitem
- name: SearchResults
  property_count: 3
  slug: npm-searchresults
- name: StagePackageList
  property_count: 4
  slug: npm-stage-package-list
- name: StagePackageVersion
  property_count: 10
  slug: npm-stage-package-version
- name: StagedPackumentRequest
  property_count: 18
  slug: npm-staged-packument-request
- name: TokenCreateRequest
  property_count: 4
  slug: npm-token-create-request
- name: Token
  property_count: 7
  slug: npm-token
- name: TokenWithValue
  property_count: 7
  slug: npm-token-with-value
- name: TokenCreateRequest
  property_count: 4
  slug: npm-tokencreaterequest
- name: TokenWithValue
  property_count: 1
  slug: npm-tokenwithvalue
- name: TrustedPublisherRequest
  property_count: 5
  slug: npm-trusted-publisher-request
- name: TrustedPublisher
  property_count: 7
  slug: npm-trusted-publisher
- name: TrustedPublisher
  property_count: 7
  slug: npm-trustedpublisher
- name: TrustedPublisherRequest
  property_count: 5
  slug: npm-trustedpublisherrequest
json_structures:
- name: npm Structure
  property_count: 0
  slug: npm-structure
jsonld:
- class_count: 0
  name: Npm Context
  property_count: 8
  slug: npm-context
layout: provider
modified: '2026-05-19'
name: npm
nav: Providers
network: true
overview: 'npm publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Registry API, Hooks API, Downloads API, and 14 more. Tagged areas include Packages, JavaScript, Node.js, Package Management, and Registry.


  The npm catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  npm''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, engineering blog, and 39 more developer resources.'
plans:
- name: npm Plans Pricing
  plan_count: 4
  slug: npm-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: npm Rate Limits
  slug: npm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: npm — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: npm-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: npm — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: npm-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: npm API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 12
  slug: npm-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.58
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 68.0
    discoverability: 62.5
    operational_transparency: 57.1
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/npm/npm-2026-06-20T190449.png
security:
- kind: authentication
  name: npm Authentication
  slug: npm-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: npm Domain Security
  slug: npm-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: npm Vulnerability Disclosure
  slug: npm-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: npm-configure-trusted-publishing
  slug: npm-configure-trusted-publishing
  url: https://artifacts.apis.io/npm/skills/npm-configure-trusted-publishing.md
- name: npm-manage-access-tokens
  slug: npm-manage-access-tokens
  url: https://artifacts.apis.io/npm/skills/npm-manage-access-tokens.md
- name: npm-staged-publish
  slug: npm-staged-publish
  url: https://artifacts.apis.io/npm/skills/npm-staged-publish.md
slug: npm
tags:
- Packages
- JavaScript
- Node.js
- Package Management
- Registry
- Security
- Developer Tools
- npm
website: https://www.npmjs.com/
---
