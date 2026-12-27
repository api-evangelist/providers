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
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Intruder Agentic Access
  operation_count: 33
  slug: intruder-agentic-access
  summary_line: 33 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.intruder.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Intruder — 1 operation(s) for health.
  name: Intruder Health API
  phrasing_intents:
  - id: health_list
    intent: Check the API is running
    question: Is the Intruder API up and running?
  phrasing_ops: 1
  slug: intruder-health-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Issues API from Intruder — 6 operation(s) for issues.
  name: Intruder Issues API
  phrasing_intents:
  - id: issues_list
    intent: List current vulnerabilities
    question: Which vulnerabilities are currently open across my targets?
  - id: issues_occurrences_list
    intent: List occurrences of a vulnerability
    question: Where is a particular vulnerability occurring across my targets?
  - id: issues_occurrences_snooze_create
    intent: Snooze a vulnerability occurrence
    question: How do I snooze a single occurrence of a vulnerability for a set time?
  - id: issues_occurrences_comments_list
    intent: List comments on a vulnerability occurrence
    question: What comments have been left on a specific occurrence of a vulnerability?
  - id: issues_occurrences_comments_create
    intent: Comment on a vulnerability occurrence
    question: How do I add a comment to a specific occurrence of a vulnerability?
  - id: issues_occurrences_scanner_output_list
    intent: List scanner output for a vulnerability occurrence
    question: What scanner output was generated for a specific occurrence of a vulnerability?
  - id: issues_targets_list
    intent: List targets affected by an issue
    question: Which targets have been affected by a particular issue?
  phrasing_ops: 7
  slug: intruder-issues-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Licenses API from Intruder — 1 operation(s) for licenses.
  name: Intruder Licenses API
  phrasing_intents:
  - id: licenses_list
    intent: List infrastructure and application licenses
    question: Which infrastructure and application licenses do we hold?
  phrasing_ops: 1
  slug: intruder-licenses-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Occurrences API from Intruder — 1 operation(s) for occurrences.
  name: Intruder Occurrences API
  phrasing_intents:
  - id: occurrences_fixed_list
    intent: List fixed vulnerabilities
    question: Which vulnerabilities have been fixed?
  phrasing_ops: 1
  slug: intruder-occurrences-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Scans API from Intruder — 5 operation(s) for scans.
  name: Intruder Scans API
  phrasing_intents:
  - id: scans_list
    intent: List current scans
    question: Which scans are currently running on my account?
  - id: scans_create
    intent: Start a new scan
    question: How do I kick off a new vulnerability scan?
  - id: scans_schedules_list
    intent: List scheduled scans
    question: What scheduled scans are configured on my account?
  - id: scans_schedules_create
    intent: Create a scheduled scan
    question: How do I schedule a recurring vulnerability scan?
  - id: scans_schedules_partial_update
    intent: Update a scheduled scan
    question: Can I change when a scheduled scan runs?
  - id: scans_schedules_destroy
    intent: Delete a scheduled scan
    question: How do I stop a scheduled scan for good?
  - id: scans_retrieve
    intent: Get a scan's details
    question: What are the details of a specific scan?
  - id: scans_cancel_create
    intent: Cancel a scan
    question: How do I stop a scan that is still in progress?
  phrasing_ops: 8
  slug: intruder-scans-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Tags API from Intruder — 1 operation(s) for tags.
  name: Intruder Tags API
  phrasing_intents:
  - id: tags_list
    intent: List tags
    question: What tags have been created in Intruder?
  phrasing_ops: 1
  slug: intruder-tags-api
- baseURL: https://api.intruder.io
  baseurl_source: declared
  description: The Targets API from Intruder — 9 operation(s) for targets.
  name: Intruder Targets API
  phrasing_intents:
  - id: targets_list
    intent: List targets
    question: Which targets are still unscanned or unresponsive?
  - id: targets_create
    intent: Add a target
    question: How do I add a new target to Intruder?
  - id: targets_bulk_create
    intent: Bulk add targets
    question: Can I add many targets at once from a CIDR range?
  - id: targets_destroy
    intent: Delete a target
    question: How do I remove a target I no longer scan?
  - id: targets_api_schemas_list
    intent: List API schemas on a target
    question: What API schemas have been defined for a target?
  - id: targets_api_schemas_create
    intent: Add an API schema to a target
    question: How do I add a new API schema to a target?
  - id: targets_api_schemas_partial_update
    intent: Update an API schema on a target
    question: Can I change the base URL of an existing API schema?
  - id: targets_api_schemas_destroy
    intent: Delete an API schema from a target
    question: How do I remove an API schema from a target?
  phrasing_ops: 14
  slug: intruder-targets-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/intruder/capabilities/intruder-capability-edges.yml
  title: Intruder Business Capability Map
  type: CapabilityMap
  url: capabilities/intruder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intruder/agentic-access/intruder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intruder-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/intruder/rate-limits/intruder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intruder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intruder/plans/intruder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intruder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intruder/rules/intruder-rules.yml
  title: ''
  type: Spectral
  url: rules/intruder-rules.yml
- group: design
  href: https://artifacts.apis.io/intruder/json-ld/intruder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intruder-context.jsonld
- group: design
  href: https://artifacts.apis.io/intruder/vocabulary/intruder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intruder-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intruder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intruder/data-model/intruder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intruder-data-model.yml
- group: design
  href: https://artifacts.apis.io/intruder/conventions/intruder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intruder-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.intruder.io/security
- group: auth
  href: https://artifacts.apis.io/intruder/authentication/intruder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intruder-authentication.yml
- group: design
  href: https://artifacts.apis.io/intruder/errors/intruder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intruder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intruder/conformance/intruder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intruder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intruder/llms/intruder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intruder-llms.txt
- group: auth
  href: https://artifacts.apis.io/intruder/well-known/intruder-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intruder-help-security.txt
- group: agent
  href: https://artifacts.apis.io/intruder/well-known/intruder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intruder-well-known.yml
- group: other
  href: https://artifacts.apis.io/intruder/hosts/intruder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intruder-hosts.yml
- group: other
  href: https://artifacts.apis.io/intruder/vendors/intruder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intruder-vendors.yml
- group: operate
  href: https://status.intruder.io/
  title: ''
  type: StatusPage
  url: https://status.intruder.io/?_gl=1*v6z0gl*_ga*MTQwOTAxMDU5NC4xNjgyNTk3MDI0*_ga_ME4CJVYS32*MTY4NTg5MzY1Mi4xMS4xLjE2ODU4OTQyNTAuNTUuMC4w
- group: auth
  title: ''
  type: Security
  url: https://www.intruder.io/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.intruder.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.intruder.io/changelog
- group: auth
  href: https://artifacts.apis.io/intruder/security/intruder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intruder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intruder/security/intruder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intruder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intruder/security/intruder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intruder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intruder.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.intruder.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.intruder.io/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.intruder.io/docs/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://www.intruder.io/get-demo
- group: operate
  title: ''
  type: Support
  url: https://help.intruder.io/
- group: company
  title: ''
  type: Blog
  url: https://www.intruder.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intruder-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intruder.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.intruder.io/free_trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intruder.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intruder.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/intruder-io/workspace
- group: commercial
  href: https://artifacts.apis.io/intruder/terms/intruder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intruder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intruder/privacy/intruder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intruder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intruder/compliance/intruder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intruder-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/intruder/data-license/intruder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intruder-data-license.yml
created: '2026-10-20'
description: Intruder provides an AI‑powered platform that helps organizations stop security breaches before they start. Offering on‑demand cloud security, attack surface management, automated vulnerability scanning, and API security testing, Intruder combines continuous monitoring with actionable insights. Their solutions integrate with existing workflows, support compliance frameworks like SOC 2, ISO, HIPAA, and DORA, and deliver a unified view of multi‑cloud risk, enabling security teams to prioritize and remediate threats efficiently.
finops:
- has_sources: true
  method: derived
  name: Intruder Finops
  primary_unit: ''
  service_category: ''
  slug: intruder-finops
  template: true
image: https://cdn.prod.website-files.com/61dd9339d05701b1440b323d/67a491743aabcda5309e1a8e_Open%20Graph.jpg
json_schemas:
- name: AssessmentSchedulesCreateUpdateRequest
  property_count: 9
  slug: intruder-assessment-schedules-create-update-request
- name: Comment
  property_count: 6
  slug: intruder-comment
- name: Health
  property_count: 2
  slug: intruder-health
- name: PaginatedCommentList
  property_count: 4
  slug: intruder-paginated-comment-list
- name: PaginatedFixedOccurrenceList
  property_count: 4
  slug: intruder-paginated-fixed-occurrence-list
- name: PaginatedIssueList
  property_count: 4
  slug: intruder-paginated-issue-list
- name: PaginatedIssueTargetList
  property_count: 4
  slug: intruder-paginated-issue-target-list
- name: PaginatedLicensesList
  property_count: 4
  slug: intruder-paginated-licenses-list
- name: PaginatedOccurrenceList
  property_count: 4
  slug: intruder-paginated-occurrence-list
- name: PaginatedScannerOutputListList
  property_count: 4
  slug: intruder-paginated-scanner-output-list-list
- name: PaginatedTagsList
  property_count: 4
  slug: intruder-paginated-tags-list
- name: PatchedAssessmentSchedulesCreateUpdateRequest
  property_count: 9
  slug: intruder-patched-assessment-schedules-create-update-request
- name: PatchedTargetAuthenticationsRequest
  property_count: 21
  slug: intruder-patched-target-authentications-request
- name: Scan
  property_count: 11
  slug: intruder-scan
- name: TargetAuthenticationsRequest
  property_count: 21
  slug: intruder-target-authentications-request
- name: Target
  property_count: 12
  slug: intruder-target
jsonld:
- class_count: 56
  name: Intruder Context
  property_count: 109
  slug: intruder-context
layout: provider
modified: '2026-10-20'
name: Intruder
nav: Providers
network: true
overview: 'Intruder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Issues API, Licenses API, and 4 more. Tagged areas include Company, Security, Cloud, Artificial Intelligence, and Platform.


  The Intruder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Intruder''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Intruder Plans Pricing
  plan_count: 4
  slug: intruder-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Intruder Rate Limits
  slug: intruder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Intruder API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: intruder-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.83
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 42.4
    discoverability: 85.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intruder/intruder-2026-11-03T133952.png
security:
- kind: authentication
  name: Intruder Authentication
  slug: intruder-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Intruder Domain Security
  slug: intruder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intruder Vulnerability Disclosure
  slug: intruder-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Intruder Trust Center
  slug: intruder-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
skill_count: 3
skills:
- name: intruder-create-target-with-auth-and-tag
  slug: intruder-create-target-with-auth-and-tag
  url: https://artifacts.apis.io/intruder/skills/intruder-create-target-with-auth-and-tag.md
- name: intruder-issues-snooze-occurrence
  slug: intruder-issues-snooze-occurrence
  url: https://artifacts.apis.io/intruder/skills/intruder-issues-snooze-occurrence.md
- name: intruder-start-scan
  slug: intruder-start-scan
  url: https://artifacts.apis.io/intruder/skills/intruder-start-scan.md
slug: intruder
tags:
- Company
- Security
- Cloud
- Artificial Intelligence
- Platform
website: https://intruder.io/
---
