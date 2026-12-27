---
access_model:
  confidence: high
  label: Free; API credentials provisioned by the Linux Foundation
  onboarding: unknown
  pricing: free
  public: false
  source:
  - https://docs.linuxfoundation.org/lfx/community-management
  - https://github.com/linuxfoundation/crowd.dev/blob/main/docs/adr/0016-akrites-cdp-public-api-authentication.md
  - '{''url'': ''https://crowd.dev'', ''status'': 301, ''note'': ''declared website redirects to https://github.com/linuxfoundation/crowd.dev — a different registrable domain (crowd.dev -> github.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Crowd.dev Agentic Access
  operation_count: 56
  slug: crowddev-agentic-access
  summary_line: 56 operations · 24 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: 'Security advisories for a package, split out of package detail. The draft contract gates these behind a dedicated read:advisories scope; until Auth0 issues it, the implementation reuses read:packages '
  name: Crowd.dev Advisories API
  phrasing_intents:
  - id: getAdvisoryDetail
    intent: Look up advisories for a package
    question: What advisories exist for a given package?
  - id: getAdvisoryDetailBatch
    intent: Look up advisories for many packages
    question: Can I check a batch of packages for advisories at once?
  phrasing_ops: 2
  slug: crowddev-advisories-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Bulk contributor affiliation lookups by GitHub handle.
  name: Crowd.dev Affiliations API
  phrasing_intents:
  - id: getBulkAffiliations
    intent: Look up affiliations for many GitHub handles
    question: How do I get affiliation data for a batch of developers at once?
  - id: getAffiliationByHandle
    intent: Look up one developer's affiliation
    question: How do I see a single developer's affiliation data by GitHub handle?
  phrasing_ops: 2
  slug: crowddev-affiliations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: 'Security contacts for a package — includes contact PII (e.g. reporter emails). The contract gates these behind a dedicated cdp:maintainers:read scope and forbids reaching them via the packages scope; '
  name: Crowd.dev Contacts API
  phrasing_intents:
  - id: getContactDetail
    intent: Look up a package's security contact
    question: Who is the security contact for a given package?
  - id: getContactDetailBatch
    intent: Look up security contacts for several packages
    question: Can I get security contact details for a list of packages at once?
  phrasing_ops: 2
  slug: crowddev-contacts-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: KPI bar metrics and activity feed.
  name: Crowd.dev Dashboard API
  phrasing_intents:
  - id: getAkritesMetrics
    intent: Get the OSSPREY KPI bar metrics
    question: What does the OSSPREY KPI bar show?
  - id: getAkritesActivity
    intent: List stewardship activity events
    question: Who assigned packages to stewards recently?
  - id: getOsspreyMetrics
    intent: Get the global KPI bar metrics
    question: What seven metrics are in the sticky KPI bar?
  - id: listStewardshipActivity
    intent: List stewardship events
    question: Which packages changed status recently?
  phrasing_ops: 4
  slug: crowddev-dashboard-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Retrieve maintainer roles for a member.
  name: Crowd.dev Maintainer Roles API
  phrasing_intents:
  - id: getMemberMaintainerRoles
    intent: List a member's maintainer roles
    question: Which projects has a member served as maintainer on?
  phrasing_ops: 1
  slug: crowddev-maintainer-roles-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: API endpoints for managing project affiliations, including listing and bulk updating affiliation relationships within a profile.
  name: Crowd.dev Member Affiliations API
  phrasing_intents:
  - id: getMemberByMemberIdAffiliation
    intent: List a member's project affiliations
    question: Which projects is a given member affiliated with?
  - id: patchMemberByMemberIdAffiliation
    intent: Update a member's project affiliations
    question: How do I change which projects a member is affiliated with?
  phrasing_ops: 2
  slug: crowddev-member-affiliations-api-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Manage and verify member identities across platforms.
  name: Crowd.dev Member Identities API
  phrasing_intents:
  - id: getMemberIdentities
    intent: List a member's identities
    question: What identities are on a member's profile?
  - id: createMemberIdentity
    intent: Add an identity to a member
    question: How do I add a GitHub username to a member's profile?
  - id: verifyMemberIdentity
    intent: Verify or reject a member identity
    question: How do I mark a member's identity as verified?
  phrasing_ops: 3
  slug: crowddev-member-identities-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: API endpoints for managing work history organizations, including creating, reading, updating, and deleting organization relationships for profiles.
  name: Crowd.dev Member Organizations API
  phrasing_intents:
  - id: getMemberByMemberIdOrganization
    intent: List a member's work history organizations
    question: Which organizations has a member worked for?
  - id: postMemberByMemberIdOrganization
    intent: Add an organization to a member's work history
    question: How do I add an organization to a member's work history?
  - id: patchMemberByMemberIdOrganizationByWorkHistoryId
    intent: Update a member's work history organization
    question: How do I change the title or dates of an organization in a member's work history?
  - id: deleteMemberByMemberIdOrganizationByWorkHistoryId
    intent: Delete a member's work history organization
    question: Can I remove an organization from a member's work history?
  phrasing_ops: 4
  slug: crowddev-member-organizations-api-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Resolve member profiles by identity.
  name: Crowd.dev Members API
  phrasing_intents:
  - id: createMember
    intent: Create a member profile with identities
    question: How do I add a new member to CDP with their GitHub and email?
  - id: resolveMember
    intent: Find a member from LFX IDs or emails
    question: How do I find the CDP member ID for a contributor?
  phrasing_ops: 2
  slug: crowddev-members-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Look up and create organizations.
  name: Crowd.dev Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Look up an organization by domain or name
    question: How do I find an organization's details from its domain?
  - id: createOrganization
    intent: Create an organization with a verified domain
    question: How do I create a new organization with a verified primary domain?
  phrasing_ops: 2
  slug: crowddev-organizations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Package detail — requires read:packages and read:stewardships (see TODO above).
  name: Crowd.dev Packages API
  phrasing_intents:
  - id: getPackageDetail
    intent: Get package detail from a package URL (PURL)
    question: How do I look up a package's details from its PURL?
  - id: getPackageDetailBatch
    intent: Look up many packages by PURL in one request
    question: Can I fetch full details for a batch of packages in a single request?
  - id: listAkritesPackages
    intent: List packages with stewardship data
    question: Which critical packages have stewardship data and how are they ranked?
  - id: getAkritesPackagesScatter
    intent: Get risk matrix scatter data
    question: Where are all critical packages plotted on the risk matrix scatter?
  - id: getAkritesPackagesMetrics
    intent: Get package count metrics
    question: How many critical packages are there in total?
  - id: getAkritesPackageDetail
    intent: Get full package detail
    question: How do I see risk signals, advisories and stewardship for one package?
  - id: getAkritesPackageAdvisories
    intent: List security advisories for a package
    question: What security advisories affect a given package?
  - id: getAkritesPackageHistory
    intent: Get stewardship history for a package
    question: Who has stewardship of a package and what have they done?
  phrasing_ops: 14
  slug: crowddev-packages-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: View and override per-project affiliation data for a member.
  name: Crowd.dev Project Affiliations API
  phrasing_intents:
  - id: getMemberProjectAffiliations
    intent: List a member's project affiliations
    question: Which projects has a member been affiliated with?
  - id: patchMemberProjectAffiliation
    intent: Override a member's project affiliations
    question: How do I set a member's affiliations on one project?
  phrasing_ops: 2
  slug: crowddev-project-affiliations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Admin-initiated stewardship mutations.
  name: Crowd.dev Stewardship Actions API
  phrasing_intents:
  - id: openStewardship
    intent: Open a package for stewardship
    question: How do I make a package available for stewardship?
  - id: assignSteward
    intent: Assign a steward to a stewardship
    question: How do I assign a steward to a package stewardship?
  - id: escalateStewardship
    intent: Escalate a stewardship
    question: How do I escalate a stewardship to a resolution path?
  - id: updateStewardshipStatus
    intent: Change a stewardship's status
    question: How do I mark a stewardship as active or inactive?
  phrasing_ops: 4
  slug: crowddev-stewardship-actions-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Stewardship state — individual and batch.
  name: Crowd.dev Stewardship API
  phrasing_intents:
  - id: batchGetStewardship
    intent: Look up stewardship state for many packages
    question: Which packages in my list are assigned a steward?
  phrasing_ops: 1
  slug: crowddev-stewardship-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Open, assign, escalate, and update stewardship status.
  name: Crowd.dev Stewardships API
  phrasing_intents:
  - id: getMyPackages
    intent: List packages I steward
    question: Which open-source packages am I currently stewarded on?
  - id: getMyActivity
    intent: Show my stewardship activity feed
    question: What's the latest activity across the packages I steward?
  - id: openStewardship
    intent: Open a stewardship for a package
    question: How do I take stewardship of a package I've never managed before?
  - id: assignSteward
    intent: Assign a steward to a stewardship
    question: How do I add a co-steward to an existing stewardship?
  - id: escalateStewardship
    intent: Escalate a stewardship
    question: How do I escalate a stewardship to a resolution path?
  - id: updateStewardshipStatus
    intent: Update a stewardship's status
    question: How do I mark a stewardship as inactive?
  phrasing_ops: 6
  slug: crowddev-stewardships-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Manage and verify member work experiences (organization affiliations).
  name: Crowd.dev Work Experiences API
  phrasing_intents:
  - id: getMemberWorkExperiences
    intent: List a member's work experiences
    question: What jobs has a member held over their career?
  - id: createMemberWorkExperience
    intent: Add a work experience to a member
    question: How do I add a past job to a member's profile?
  - id: updateMemberWorkExperience
    intent: Replace a member's work experience
    question: How do I correct the dates on a member's existing job?
  - id: verifyMemberWorkExperience
    intent: Verify or reject a work experience
    question: How do I approve a member's submitted job?
  - id: deleteMemberWorkExperience
    intent: Remove a member's work experience
    question: How do I delete a job from a member's profile?
  phrasing_ops: 5
  slug: crowddev-work-experiences-api
artifact_total: 42
collections:
- collection_type: open
  name: CDP → Akrites External Advisories API
  slug: open-crowddev-advisories-api
- collection_type: open
  name: CDP → Akrites External Advisories Affiliations API
  slug: open-crowddev-affiliations-api
- collection_type: open
  name: CDP → Akrites External Advisories Contacts API
  slug: open-crowddev-contacts-api
- collection_type: open
  name: CDP → Akrites External Advisories Dashboard API
  slug: open-crowddev-dashboard-api
- collection_type: open
  name: CDP → Akrites External Advisories Maintainer Roles API
  slug: open-crowddev-maintainer-roles-api
- collection_type: open
  name: CDP → Akrites External Advisories Member Affiliations API API
  slug: open-crowddev-member-affiliations-api-api
- collection_type: open
  name: CDP → Akrites External Advisories Member Identities API
  slug: open-crowddev-member-identities-api
- collection_type: open
  name: CDP → Akrites External Advisories Member Organizations API API
  slug: open-crowddev-member-organizations-api-api
- collection_type: open
  name: CDP → Akrites External Advisories Members API
  slug: open-crowddev-members-api
- collection_type: open
  name: CDP → Akrites External Advisories Organizations API
  slug: open-crowddev-organizations-api
- collection_type: open
  name: CDP → Akrites External Advisories Packages API
  slug: open-crowddev-packages-api
- collection_type: open
  name: CDP → Akrites External Advisories Project Affiliations API
  slug: open-crowddev-project-affiliations-api
- collection_type: open
  name: CDP → Akrites External Advisories Stewardship Actions API
  slug: open-crowddev-stewardship-actions-api
- collection_type: open
  name: CDP → Akrites External Advisories Stewardship API
  slug: open-crowddev-stewardship-api
- collection_type: open
  name: CDP → Akrites External Advisories Stewardships API
  slug: open-crowddev-stewardships-api
- collection_type: open
  name: CDP → Akrites External Advisories Work Experiences API
  slug: open-crowddev-work-experiences-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.linuxfoundation.org/lfx/community-management
- group: other
  href: https://artifacts.apis.io/crowddev/capabilities/crowddev-capability-edges.yml
  title: Crowd.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/crowddev-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/linuxfoundation/crowd.dev/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/linuxfoundation/crowd.dev/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/linuxfoundation/crowd.dev/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/crowddev/security/crowddev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowddev-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crowddev/agentic-access/crowddev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crowddev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crowddev/scopes/crowddev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crowddev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/crowddev/authentication/crowddev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crowddev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://crowd.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.crowd.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linuxfoundation.org/lfx/community-management
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linuxfoundation.org/lfx/community-management/quick-start-guide
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/linuxfoundation/crowd.dev/tree/main/backend/src/api/public
- group: operate
  title: ''
  type: Support
  url: https://jira.linuxfoundation.org/plugins/servlet/desk/portal/4
- group: start
  title: ''
  type: SignUp
  url: https://cm.lfx.dev/project-groups
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linuxfoundation.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linuxfoundation.org/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.crowd.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CrowdDotDev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/linuxfoundation/crowd.dev
- group: commercial
  title: ''
  type: License
  url: https://github.com/linuxfoundation/crowd.dev/blob/main/LICENSE
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lfx.dev
- group: design
  href: https://artifacts.apis.io/crowddev/lifecycle/crowddev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crowddev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crowddev/conventions/crowddev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crowddev-conventions.yml
- group: design
  href: https://artifacts.apis.io/crowddev/errors/crowddev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crowddev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crowddev/data-model/crowddev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crowddev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/crowddev/mcp/crowddev-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/crowddev-mcp.yml
- group: design
  href: https://artifacts.apis.io/crowddev/conformance/crowddev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crowddev-conformance.yml
- group: other
  href: https://artifacts.apis.io/crowddev/overlays/crowddev-cdp-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crowddev-cdp-public-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crowddev/llms/crowddev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowddev-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.linuxfoundation.org/lfx/llms.txt
- group: agent
  href: https://artifacts.apis.io/crowddev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/crowddev/changelog/crowddev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crowddev-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/crowddev/plans/crowddev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crowddev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crowddev/rate-limits/crowddev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crowddev-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/crowddev/sandbox/crowddev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crowddev-sandbox.yml
- group: build
  href: https://artifacts.apis.io/crowddev/cli/crowddev-cli.yml
  title: ''
  type: CLI
  url: cli/crowddev-cli.yml
- group: commercial
  href: https://artifacts.apis.io/crowddev/terms/crowddev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crowddev-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/crowddev/data-license/crowddev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crowddev-data-license.yml
created: '2026-07-17'
description: Crowd.dev is an open-source developer data platform that centralizes community, product, and commercial data to unify contributor identities, resolve who is engaging with an open-source project, and activate that data for developer relations and community-led growth. Founded in Berlin and backed by Seedcamp, crowd.dev was acquired by the Linux Foundation in April 2024 and now powers the LFX Community Data Platform (CDP). The codebase is Apache-2.0 open source at github.com/CrowdDotDev (now linuxfoundation/crowd.dev), and the CDP Public API exposes transactional REST endpoints for member and organization profiles, identity verification, work-experience and project-affiliation management, contributor affiliation lookups, and open-source package/stewardship intelligence.
finops:
- has_sources: true
  method: derived
  name: Crowd.dev Finops
  primary_unit: ''
  service_category: ''
  slug: crowddev-finops
  template: true
image: https://avatars.githubusercontent.com/u/85551972?v=4
layout: provider
modified: '2026-09-16'
name: Crowd.dev
nav: Providers
network: true
overview: 'Crowd.dev publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Advisories API, Affiliations API, Contacts API, and 13 more. Tagged areas include Company, Community, Developer Relations, Developer Data Platform, and Identity Resolution.


  The Crowd.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Crowd.dev''s developer surface includes pricing, authentication, documentation, getting-started guide, API reference, support, signup flow, and 33 more developer resources.'
plans:
- name: Crowd.dev Plans Pricing
  plan_count: 1
  slug: crowddev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Crowd.dev Rate Limits
  slug: crowddev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Crowd.dev API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 7
    warn: 6
  slug: crowddev-rules
scopes:
- name: Crowd.dev Scopes
  scope_count: 17
  slug: crowddev-scopes
  summary_line: 17 scopes · clientCredentials
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.67
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 58.0
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/crowddev/crowddev-2026-07-25T210805.png
security:
- kind: authentication
  name: Crowd.dev Authentication
  slug: crowddev-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Crowd.dev Domain Security
  slug: crowddev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Look up contributor affiliations by GitHub handle
  slug: crowddev-contributor-affiliation-lookup
  url: https://artifacts.apis.io/crowddev/skills/crowddev-contributor-affiliation-lookup.md
- name: Resolve and verify a member identity
  slug: crowddev-resolve-and-verify-identity
  url: https://artifacts.apis.io/crowddev/skills/crowddev-resolve-and-verify-identity.md
slug: crowddev
tags:
- Company
- Community
- Developer Relations
- Developer Data Platform
- Identity Resolution
- Open Source
- Community Data Platform
- Open Source Intelligence
website: https://crowd.dev
---
