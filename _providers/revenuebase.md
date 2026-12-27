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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: RevenueBase Agentic Access
  operation_count: 13
  slug: revenuebase-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The Account API from RevenueBase — 2 operation(s) for account.
  name: RevenueBase Account API
  phrasing_intents:
  - id: get_usage_v2_account_balance_get
    intent: Check my remaining validation credits
    question: How many validation credits are left on my account?
  - id: rotate_api_key_v2_account_api_keys_rotate_post
    intent: Rotate my API key
    question: How do I rotate my API key and invalidate the old one?
  phrasing_ops: 2
  slug: revenuebase-account-api
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The Email API from RevenueBase — 2 operation(s) for email.
  name: RevenueBase Email API
  phrasing_intents:
  - id: verify_email_v2_email_verify_post
    intent: Verify one email address
    question: Is this email address valid, and how many credits does it cost?
  - id: verify_email_batch_v2_email_verify_batch_post
    intent: Verify a batch of email addresses
    question: How do I verify a whole list of email addresses at once?
  phrasing_ops: 2
  slug: revenuebase-email-api
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The Jobs API from RevenueBase — 4 operation(s) for jobs.
  name: RevenueBase Jobs API
  phrasing_intents:
  - id: list_jobs_v2_jobs_get
    intent: List active batch jobs
    question: Which batch jobs are still queued or processing on my account?
  - id: get_job_v2_jobs__process_id__get
    intent: Check a batch job's status
    question: Has my batch job finished processing yet?
  - id: cancel_job_v2_jobs__process_id__cancel_post
    intent: Cancel a batch job
    question: How do I stop a batch job that is still processing?
  - id: download_job_v2_jobs__process_id__download_get
    intent: Download a batch job's results
    question: Where do I download the output file from a completed batch job?
  phrasing_ops: 4
  slug: revenuebase-jobs-api
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The Organization API from RevenueBase — 2 operation(s) for organization.
  name: RevenueBase Organization API
  phrasing_intents:
  - id: resolve_company_v2_organization_resolve_post
    intent: Match a company name to a verified record
    question: How do I find the verified company record for a name like Acme Inc.?
  - id: discover_company_v2_organization_discover_post
    intent: Discover organizations by keyword
    question: How do I find companies that match a keyword like software or healthcare?
  phrasing_ops: 2
  slug: revenuebase-organization-api
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The health API from RevenueBase — 2 operation(s) for health.
  name: RevenueBase Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check liveness
    question: Is the contact refresh service up?
  - id: health_ready_health_ready_get
    intent: Check readiness
    question: Is the service ready to handle contact refresh requests?
  phrasing_ops: 2
  slug: revenuebase-health-api
- baseURL: https://api.revenuebase.ai
  baseurl_source: declared
  description: The Contact API from RevenueBase — 1 operation(s) for contact.
  name: RevenueBase Contact API
  phrasing_intents:
  - id: refresh_email_v2_contact_refresh_email_post
    intent: Resolve an email to a person's contacts
    question: Which contact record belongs to a given email address?
  phrasing_ops: 1
  slug: revenuebase-contact-api
artifact_total: 22
collections:
- collection_type: open
  name: Revenuebase API v2 Account API
  slug: open-revenuebase-account-api
- collection_type: open
  name: Revenuebase API v2 Account Email API
  slug: open-revenuebase-email-api
- collection_type: open
  name: Revenuebase API v2 Account Jobs API
  slug: open-revenuebase-jobs-api
- collection_type: open
  name: Revenuebase API v2 Account Organization API
  slug: open-revenuebase-organization-api
common:
- group: agent
  href: https://artifacts.apis.io/revenuebase/mcp/revenuebase-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/revenuebase-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/revenuebase/capabilities/revenuebase-capability-edges.yml
  title: RevenueBase Business Capability Map
  type: CapabilityMap
  url: capabilities/revenuebase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revenuebase/agentic-access/revenuebase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revenuebase-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://revenuebase.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.revenuebase.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.revenuebase.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.revenuebase.ai/api-reference/v2/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.revenuebase.ai/docs/getting-started/overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.revenuebase.ai/api-reference/v2/make-first-call
- group: auth
  href: https://artifacts.apis.io/revenuebase/authentication/revenuebase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revenuebase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/revenuebase/security/revenuebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revenuebase-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/revenuebase/openapi/_original/revenuebase-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/revenuebase-openapi.json
- group: other
  href: https://artifacts.apis.io/revenuebase/overlays/revenuebase-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revenuebase-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/revenuebase/mcp/revenuebase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revenuebase-mcp.yml
- group: design
  href: https://artifacts.apis.io/revenuebase/errors/revenuebase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revenuebase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revenuebase/conventions/revenuebase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revenuebase-conventions.yml
- group: design
  href: https://artifacts.apis.io/revenuebase/conformance/revenuebase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revenuebase-conformance.yml
- group: design
  href: https://artifacts.apis.io/revenuebase/lifecycle/revenuebase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revenuebase-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/revenuebase/lifecycle/revenuebase-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/revenuebase-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revenuebase.ai/
- group: operate
  href: https://artifacts.apis.io/revenuebase/changelog/revenuebase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revenuebase-changelog.yml
- group: design
  href: https://artifacts.apis.io/revenuebase/data-model/revenuebase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revenuebase-data-model.yml
- group: build
  href: https://artifacts.apis.io/revenuebase/packages/revenuebase-packages.yml
  title: ''
  type: Packages
  url: packages/revenuebase-packages.yml
- group: build
  href: https://artifacts.apis.io/revenuebase/packages/revenuebase-packages.yml
  title: ''
  type: SDKs
  url: packages/revenuebase-packages.yml
- group: agent
  href: https://artifacts.apis.io/revenuebase/well-known/revenuebase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revenuebase-well-known.yml
- group: agent
  href: https://artifacts.apis.io/revenuebase/llms/revenuebase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revenuebase-llms.txt
- group: agent
  href: https://artifacts.apis.io/revenuebase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/revenuebase/rate-limits/revenuebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revenuebase-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://revenuebase.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://revenuebase.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.revenuebase.ai/
- group: start
  title: ''
  type: Login
  url: https://app.revenuebase.ai/
- group: operate
  title: ''
  type: Support
  url: https://revenuebase.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revenuebase
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revenuebase.ai/stc-01-14-2024
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revenuebase.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revenue-base/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/revenuebase
- group: other
  href: https://artifacts.apis.io/revenuebase/a2a/revenuebase-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/revenuebase-a2a.yml
- group: build
  href: https://artifacts.apis.io/revenuebase/mcp/revenuebase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/revenuebase-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/revenuebase/skills/revenuebase-provider-skill.md
  title: ''
  type: AgentSkill
  url: skills/revenuebase-provider-skill.md
- group: commercial
  href: https://artifacts.apis.io/revenuebase/plans/revenuebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revenuebase-plans-pricing.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.revenuebase.ai/docs/release-notes
- group: operate
  title: ''
  type: Contact
  url: mailto:sales@revenuebase.ai
- group: commercial
  href: https://artifacts.apis.io/revenuebase/terms/revenuebase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revenuebase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revenuebase/privacy/revenuebase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revenuebase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revenuebase/eligibility/revenuebase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revenuebase-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/revenuebase/data-license/revenuebase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revenuebase-data-license.yml
created: '2026-07-17'
description: RevenueBase is a B2B data infrastructure platform — "the trust layer for B2B data" — providing 400M+ continuously verified contacts (399M as of the August 2026 release notes) and 65M+ companies delivered via Snowflake, S3, Gigasheet, or a REST API. Core capabilities include real-time and batch email verification, deterministic and semantic company matching/resolution, organization discovery, and record enrichment, with data filterable by headcount, revenue, funding stage, industry, job title, seniority, geography, and tech stack. The v2 REST API authenticates with an API key in the x-key header and meters usage in credits. Originally surfaced as a Bessemer Venture Partners portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: RevenueBase Finops
  primary_unit: credit
  service_category: ''
  slug: revenuebase-finops
  template: false
image: https://cdn.prod.website-files.com/69aeeb63d4c5075af2fb954d/69dcb129729f9ab3c0816e26_RevenueBase-Favicon-32x32px.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.revenuebase.ai over HTTP; 3 tools listed.
  name: RevenueBase
  slug: revenuebase
modified: '2026-08-13'
name: RevenueBase
nav: Providers
network: true
overview: 'RevenueBase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Email API, Jobs API, and 3 more. Tagged areas include Company, B2B Data, Data Enrichment, Email Verification, and Contact Data.


  The RevenueBase catalog on APIs.io includes 1 Spectral governance ruleset.


  RevenueBase''s developer surface includes documentation, API reference, getting-started guide, quickstart, authentication, changelog, engineering blog, and 41 more developer resources.'
plans:
- name: RevenueBase Plans Pricing
  plan_count: 10
  slug: revenuebase-plans-pricing
- name: RevenueBase Price Estimates
  plan_count: 0
  slug: revenuebase-price-estimates
random_paper: 13
rate_limits:
- limit_count: 2
  name: RevenueBase Rate Limits
  slug: revenuebase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: RevenueBase API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: revenuebase-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 31.8
    contract_quality: 52.8
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/revenuebase/revenuebase-2026-08-17T081544.png
security:
- kind: authentication
  name: RevenueBase Authentication
  slug: revenuebase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RevenueBase Domain Security
  slug: revenuebase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Revenuebase
  slug: revenuebase-provider-skill
  url: https://artifacts.apis.io/revenuebase/skills/revenuebase-provider-skill.md
- name: revenuebase-resolve-organizations
  slug: revenuebase-resolve-organizations
  url: https://artifacts.apis.io/revenuebase/skills/revenuebase-resolve-organizations.md
- name: revenuebase-verify-emails
  slug: revenuebase-verify-emails
  url: https://artifacts.apis.io/revenuebase/skills/revenuebase-verify-emails.md
slug: revenuebase
tags:
- Company
- B2B Data
- Data Enrichment
- Email Verification
- Contact Data
- Company Data
- Lead Intelligence
- Sales Intelligence
- A2A
website: https://revenuebase.ai/
---
