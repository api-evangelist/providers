---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: paginated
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 9
  name: Whistleblower Software Agentic Access
  operation_count: 115
  slug: whistleblowersoftware-agentic-access
  summary_line: 115 operations · 62 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A tracked company hardware asset like pc's and servers. Assets support hierarchical parent/child connections, letting you model a chain of linked assets and traverse it through the API.
  name: Whistleblower Software Assets API
  slug: whistleblowersoftware-assets-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: An organizational unit or business area within the company, such as customer support, payment processing, or IT operations. Used to scope and organize other entities (processes, risks, controls, etc.)
  name: Whistleblower Software Business Functions API
  slug: whistleblowersoftware-business-functions-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: Contracts represent the formal agreements your organization has with customers, suppliers, and partners. They define the terms, obligations, and responsibilities that govern these relationships.<br />
  name: Whistleblower Software Contracts API
  slug: whistleblowersoftware-contracts-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A structured set of controls grouped under a compliance standard (e.g. ISO 27001, NIS2, DORA), used to operationalize that standard instead of tracking it in static documents or spreadsheets.<br /><br
  name: Whistleblower Software Control Frameworks API
  slug: whistleblowersoftware-control-frameworks-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A named collection of controls within a control framework, used purely for organization.
  name: Whistleblower Software Control Groups API
  slug: whistleblowersoftware-control-groups-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A custom status label for controls.
  name: Whistleblower Software Control Statuses API
  slug: whistleblowersoftware-control-statuses-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A single, named measure within a control framework (e.g. AC-2.1) — the abstract "you must do X" from the standard.<br /> Implemented and evidenced via a control response.
  name: Whistleblower Software Controls API
  slug: whistleblowersoftware-controls-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A customer of your organization, optionally linked to your business functions. Like suppliers, a customer can have a contact person recorded on it, which questionnaires can be sent to in order to gath
  name: Whistleblower Software Customers API
  slug: whistleblowersoftware-customers-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: Data categories that are be available to choose from when adding processing activities.
  name: Whistleblower Software Data Categories API
  slug: whistleblowersoftware-data-categories-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A request from an individual to access, correct, or delete their personal data (GDPR).
  name: Whistleblower Software Data Subject Requests API
  slug: whistleblowersoftware-data-subject-requests-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: An organizational department within the company.
  name: Whistleblower Software Departments API
  slug: whistleblowersoftware-departments-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: Employees maps and registers information on your internal and external employees. Employees is a bit different than other resources, because it's tied to a physical person that can do some actions - m
  name: Whistleblower Software Employees API
  slug: whistleblowersoftware-employees-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: Generates a pre-signed upload URL for attaching a file to an entity.<br /> Not a listable resource — call it to get a URL to upload to before referencing the file elsewhere.<br /><br /> See the <a hre
  name: Whistleblower Software Files API
  slug: whistleblowersoftware-files-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A user-defined way to group entities into folders, for organization in the UI.
  name: Whistleblower Software Folders API
  slug: whistleblowersoftware-folders-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A recorded security or compliance incident.
  name: Whistleblower Software Incidents API
  slug: whistleblowersoftware-incidents-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A company policy document that employees are required to accept.<br /> Includes its published versions and the employee acceptances recorded against them.
  name: Whistleblower Software Policies API
  slug: whistleblowersoftware-policies-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A documented internal business process. Like assets, processes support hierarchical parent/child connections, letting you model sub-processes and traverse the hierarchy through the API.
  name: Whistleblower Software Processes API
  slug: whistleblowersoftware-processes-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: Processing activities describe how your organization collects, uses, stores, and manages personal data. They provide a clear overview of what data is being processed, for what purpose, and which syste
  name: Whistleblower Software Processing Activities API
  slug: whistleblowersoftware-processing-activities-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A set of questions sent to suppliers or internal users for assessment.
  name: Whistleblower Software Questionnaires API
  slug: whistleblowersoftware-questionnaires-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A template defining a recurring or structured task.<br /> Each occurrence it generates over time is a task.
  name: Whistleblower Software Recurring Tasks API
  slug: whistleblowersoftware-recurring-tasks-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A risk category (previously risk type) groups related risks (e.g., Operational, Legal, Information Security) and defines their scoring model.
  name: Whistleblower Software Risk Categories API
  slug: whistleblowersoftware-risk-categories-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A risk is a possible event that can have a negative effect on the company. Each risk uses one risk category, which gives the scale for its scores.
  name: Whistleblower Software Risks API
  slug: whistleblowersoftware-risks-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A role assigned to employees and users, used to assign responsibility for entities by role rather than by individual.
  name: Whistleblower Software Roles API
  slug: whistleblowersoftware-roles-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A category of data subjects in a processing activity, e.g. customers or employees.
  name: Whistleblower Software Subject Categories API
  slug: whistleblowersoftware-subject-categories-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: An external vendor or service provider, direct or indirect. Like customers, a supplier can have a contact person recorded on it, which questionnaires can be sent to in order to gather compliance infor
  name: Whistleblower Software Suppliers API
  slug: whistleblowersoftware-suppliers-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A tracked IT system or application. Systems can be linked to processing activities, connecting them to how the organization handles personal data under GDPR.
  name: Whistleblower Software Systems API
  slug: whistleblowersoftware-systems-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A custom status label for tasks.
  name: Whistleblower Software Task Statuses API
  slug: whistleblowersoftware-task-statuses-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A work item assigned to users with a defined completion flow.
  name: Whistleblower Software Tasks API
  slug: whistleblowersoftware-tasks-api
- baseURL: https://api.formalize.com
  baseurl_source: declared
  description: A person with a login account in Formalize.<br /><br /> Should not be confused with <a href="#tag/employees">Employees</a>.
  name: Whistleblower Software Users API
  slug: whistleblowersoftware-users-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/whistleblowersoftware/agentic-access/whistleblowersoftware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whistleblowersoftware-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/whistleblowersoftware/rate-limits/whistleblowersoftware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whistleblowersoftware-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whistleblowersoftware/plans/whistleblowersoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whistleblowersoftware-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/rules/whistleblowersoftware-rules.yml
  title: ''
  type: Spectral
  url: rules/whistleblowersoftware-rules.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/vocabulary/whistleblowersoftware-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whistleblowersoftware-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whistleblowersoftware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/conventions/whistleblowersoftware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whistleblowersoftware-conventions.yml
- group: operate
  href: https://artifacts.apis.io/whistleblowersoftware/lifecycle/whistleblowersoftware-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/whistleblowersoftware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/lifecycle/whistleblowersoftware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whistleblowersoftware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/errors/whistleblowersoftware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whistleblowersoftware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whistleblowersoftware/conformance/whistleblowersoftware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whistleblowersoftware-conformance.yml
- group: other
  href: https://artifacts.apis.io/whistleblowersoftware/overlays/whistleblowersoftware-formalize-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whistleblowersoftware-formalize-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/whistleblowersoftware/llms/whistleblowersoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whistleblowersoftware-llms.txt
- group: auth
  href: https://artifacts.apis.io/whistleblowersoftware/well-known/whistleblowersoftware-support-formalize-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whistleblowersoftware-support-formalize-com-security.txt
- group: auth
  href: https://artifacts.apis.io/whistleblowersoftware/well-known/whistleblowersoftware-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whistleblowersoftware-security.txt
- group: agent
  href: https://artifacts.apis.io/whistleblowersoftware/well-known/whistleblowersoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whistleblowersoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/whistleblowersoftware/hosts/whistleblowersoftware-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whistleblowersoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/whistleblowersoftware/vendors/whistleblowersoftware-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/whistleblowersoftware-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whistleblowersoftware.com/
- group: auth
  href: https://artifacts.apis.io/whistleblowersoftware/authentication/whistleblowersoftware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whistleblowersoftware-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whistleblowersoftware/security/whistleblowersoftware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whistleblowersoftware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whistleblowersoftware/security/whistleblowersoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whistleblowersoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whistleblowersoftware.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://whistleblowersoftware.com/en/prices
- group: company
  title: ''
  type: Blog
  url: https://whistleblowersoftware.com/en/compliance-blog
- group: operate
  title: ''
  type: Support
  url: https://support.whistleblowersoftware.com/
- group: operate
  title: ''
  type: Contact
  url: https://whistleblowersoftware.com/en/contact-us
- group: auth
  title: ''
  type: Security
  url: https://whistleblowersoftware.com/en/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.formalize.com/trust-center/9a4ba92a-188b-4525-bb49-3846e7826cac
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whistleblowersoftware.com/en/terms-and-conditions-company/2024
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whistleblowersoftware.com/en/privacy-policy
created: '2026-12-25'
description: Whistleblower Software (Whistleblower Software ApS, now operating as Whistleblower Software by Formalize, part of Formalize ApS) is a Danish SaaS provider of a web-based whistleblowing system for organisations that need to comply with the EU Whistleblowing Directive. The platform combines an anonymous reporting channel, end-to-end encrypted secure messaging with reporters and case management, is GDPR compliant and ISAE 3000 audited, publishes a trust center, and is sold directly and through a partner program for law firms and consultancies.
image: https://d3ok3lzjud9c6r.cloudfront.net/8a905789-c43b-4d9d-9c1f-ca33e2628939/assets/images/optimized/open-graph-logo.png
layout: provider
modified: '2026-12-25'
name: Whistleblower Software
nav: Providers
network: true
overview: 'Whistleblower Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Assets API, Business Functions API, Contracts API, and 26 more. Tagged areas include Company, Whistleblowing, Compliance, Case Management, and GDPR.


  The Whistleblower Software catalog on APIs.io includes 1 Spectral governance ruleset.


  Whistleblower Software''s developer surface includes authentication, pricing, engineering blog, support, and 27 more developer resources.'
plans:
- name: Whistleblower Software Plans Pricing
  plan_count: 12
  slug: whistleblowersoftware-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Whistleblower Software Rate Limits
  slug: whistleblowersoftware-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Whistleblower Software API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: whistleblowersoftware-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Whistleblower Software Authentication
  slug: whistleblowersoftware-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Whistleblower Software Domain Security
  slug: whistleblowersoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Whistleblower Software Vulnerability Disclosure
  slug: whistleblowersoftware-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: whistleblowersoftware-create-and-retrieve-contract
  slug: whistleblowersoftware-create-and-retrieve-contract
  url: https://artifacts.apis.io/whistleblowersoftware/skills/whistleblowersoftware-create-and-retrieve-contract.md
- name: handle-data-subject-request
  slug: whistleblowersoftware-handle-data-subject-request
  url: https://artifacts.apis.io/whistleblowersoftware/skills/whistleblowersoftware-handle-data-subject-request.md
- name: publish-policy-version
  slug: whistleblowersoftware-publish-policy-version
  url: https://artifacts.apis.io/whistleblowersoftware/skills/whistleblowersoftware-publish-policy-version.md
- name: report-and-track-incident
  slug: whistleblowersoftware-report-and-track-incident
  url: https://artifacts.apis.io/whistleblowersoftware/skills/whistleblowersoftware-report-and-track-incident.md
- name: review-risks-and-controls
  slug: whistleblowersoftware-review-risks-and-controls
  url: https://artifacts.apis.io/whistleblowersoftware/skills/whistleblowersoftware-review-risks-and-controls.md
slug: whistleblowersoftware
tags:
- Company
- Whistleblowing
- Compliance
- Case Management
- GDPR
- Ethics Reporting
- Software-as-a-Service
website: https://whistleblowersoftware.com/en
---
