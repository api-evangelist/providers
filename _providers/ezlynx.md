---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Create and update applicants, contacts, prospects, and opportunities in the EZLynx management system and CRM so external lead-capture, marketing, and onboarding tools stay in sync without rekeying dat
  name: EZLynx Applicants and Contacts API
  slug: ezlynx-applicants-contacts-api
- description: Submit applicant and risk data to the EZLynx Rating Engine for high-volume automated comparative quoting and retrieve quote results. Surfaces the backend behind Quoting Automation Services (QAS), whic
  name: EZLynx Rating Engine API
  slug: ezlynx-rating-engine-api
- description: 'Create policy headers and retrieve policy information from the EZLynx management system so downstream accounting, servicing, and reporting systems can consume book-of-business data. Endpoints modeled '
  name: EZLynx Policies API
  slug: ezlynx-policies-api
- description: Read supporting management-system data - email templates, documents, and user data - so integrated applications can reuse an agency's content and org structure. Endpoints modeled; access is partner an
  name: EZLynx Management System Data API
  slug: ezlynx-management-system-data-api
- description: Consume EZLynx's event-driven layer - webhook notifications delivered in XML or JSON when platform data changes, such as new clients or policy updates - to trigger downstream automation. Delivery is o
  name: EZLynx Events and Webhooks API
  slug: ezlynx-events-webhooks-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ezlynx/changelog/ezlynx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ezlynx-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ezlynx.com/company/security/
- group: design
  href: https://artifacts.apis.io/ezlynx/conformance/ezlynx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezlynx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ezlynx/well-known/ezlynx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezlynx-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezlynx/hosts/ezlynx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezlynx-hosts.yml
- group: build
  href: https://artifacts.apis.io/ezlynx/integrations/ezlynx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ezlynx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ezlynx/vendors/ezlynx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezlynx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ezlynx.com/legal/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ezlynx.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ezlynx.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezlynx.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ezlynx.com/news/press-releases/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ezlynx.com/products/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ezlynx.com/why-ezlynx/onboarding-support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EZLynx
- group: auth
  href: https://artifacts.apis.io/ezlynx/security/ezlynx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ezlynx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ezlynx/security/ezlynx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ezlynx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ezlynx/security/ezlynx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezlynx-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ezlynx
- group: company
  title: ''
  type: Website
  url: https://www.ezlynx.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ezlynx.com/products/ezlynx-api-solutions/
- group: start
  title: ''
  type: SignUp
  url: https://www.ezlynx.com/solutions/enterprise/
- group: company
  title: ''
  type: Blog
  url: https://www.ezlynx.com/blog/
- group: other
  href: https://artifacts.apis.io/ezlynx/compliance/ezlynx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ezlynx-compliance.yml
coverage:
  checked: '2026-12-08'
  detail: Provider documentation is HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.ezlynx.com/insurance-api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-10'
description: EZLynx is an insurance agency platform combining real-time comparative rating, an agency management system (AMS), and CRM for independent property and casualty (P&C) insurance agencies. Part of Applied Systems since 2021, EZLynx offers enterprise API solutions that let agencies push and pull data, create and update applicants, contacts, prospects, and opportunities, create policy headers, retrieve policy and quote-result data, and drive high-volume automated quoting through the EZLynx Rating Engine and Quoting Automation Services (QAS). An event-driven layer emits webhooks in XML or JSON for platform changes. API access is partner and enterprise-gated (contact sales, OAuth 2.0), not a public self-serve developer program, so the API surface below is honestly modeled from EZLynx's public product and integration material rather than a published open reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ezlynx.png
layout: provider
modified: '2026-07-10'
name: EZLynx
nav: Providers
network: true
overview: 'EZLynx is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Comparative Rating, Agency Management System, and CRM.


  EZLynx''s developer surface includes changelog, getting-started guide, documentation, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 16.6
      score: 32.0
      weight: 0.15
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ezlynx/ezlynx-2026-07-25T214056.png
security:
- kind: domain-security
  name: EZLynx Domain Security
  slug: ezlynx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EZLynx Vulnerability Disclosure
  slug: ezlynx-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: EZLynx Trust Center
  slug: ezlynx-trust-center
  summary_line: SOC 2, CSA STAR
slug: ezlynx
tags:
- Insurance
- Insurtech
- Comparative Rating
- Agency Management System
- CRM
- Quoting
- Property and Casualty
- Applied Systems
website: https://www.ezlynx.com
---
