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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-11-28'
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
  slug: crowddev-advisories-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Bulk contributor affiliation lookups by GitHub handle.
  name: Crowd.dev Affiliations API
  slug: crowddev-affiliations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: 'Security contacts for a package — includes contact PII (e.g. reporter emails). The contract gates these behind a dedicated cdp:maintainers:read scope and forbids reaching them via the packages scope; '
  name: Crowd.dev Contacts API
  slug: crowddev-contacts-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: KPI bar metrics and activity feed.
  name: Crowd.dev Dashboard API
  slug: crowddev-dashboard-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Retrieve maintainer roles for a member.
  name: Crowd.dev Maintainer Roles API
  slug: crowddev-maintainer-roles-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: API endpoints for managing project affiliations, including listing and bulk updating affiliation relationships within a profile.
  name: Crowd.dev Member Affiliations API
  slug: crowddev-member-affiliations-api-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Manage and verify member identities across platforms.
  name: Crowd.dev Member Identities API
  slug: crowddev-member-identities-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: API endpoints for managing work history organizations, including creating, reading, updating, and deleting organization relationships for profiles.
  name: Crowd.dev Member Organizations API
  slug: crowddev-member-organizations-api-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Resolve member profiles by identity.
  name: Crowd.dev Members API
  slug: crowddev-members-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Look up and create organizations.
  name: Crowd.dev Organizations API
  slug: crowddev-organizations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Package detail — requires read:packages and read:stewardships (see TODO above).
  name: Crowd.dev Packages API
  slug: crowddev-packages-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: View and override per-project affiliation data for a member.
  name: Crowd.dev Project Affiliations API
  slug: crowddev-project-affiliations-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Admin-initiated stewardship mutations.
  name: Crowd.dev Stewardship Actions API
  slug: crowddev-stewardship-actions-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Stewardship state — individual and batch.
  name: Crowd.dev Stewardship API
  slug: crowddev-stewardship-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Open, assign, escalate, and update stewardship status.
  name: Crowd.dev Stewardships API
  slug: crowddev-stewardships-api
- baseURL: https://cm.lfx.dev/api/v1
  baseurl_source: declared
  description: Manage and verify member work experiences (organization affiliations).
  name: Crowd.dev Work Experiences API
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
  title: ''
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
random_paper: 4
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
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.42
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
    contract_quality: 57.3
    developer_ergonomics: 70.8
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 57.4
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
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
- name: Resolve and verify a member identity
  slug: crowddev-resolve-and-verify-identity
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
