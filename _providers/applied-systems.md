---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Read Applied Epic client (account) records - client lookup, benefits data such as employee counts and HIPAA compliance, and identifiers used for VoIP caller identification. Confirmed endpoint GET /crm
  name: Applied Epic Clients (CRM) API
  slug: applied-systems-clients-api
- description: 'Retrieve the policies attached to an Epic client. Confirmed endpoint GET /policy/v1/clients/{clientId}/policies is documented in third-party integration guides, returning coverage records for a given '
  name: Applied Epic Policies API
  slug: applied-systems-policies-api
- description: Centralize contact data for clients, prospects, carriers, and vendors, with filtering by classification, email, or account for sales and service teams. Named in Applied's own API blog; specific REST p
  name: Applied Epic Contacts API
  provenance: modeled
  slug: applied-systems-contacts-api
- description: Manage documents across Epic workflows - retrieve active attachments on a client account, upload call recordings and transcripts to accounts or activities, access proof-of-insurance attachments, and a
  name: Applied Epic Attachments API
  provenance: modeled
  slug: applied-systems-attachments-api
- description: Work with Epic activities - the actions and follow-up reminders tracked against each account. The legacy Applied Epic SDK exposed activity insert operations; the modern REST surface is behind the gate
  name: Applied Epic Activities API
  provenance: modeled
  slug: applied-systems-activities-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/applied-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/applied-systems/conformance/applied-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/applied-systems-conformance.yml
- group: agent
  href: https://artifacts.apis.io/applied-systems/well-known/applied-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/applied-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/applied-systems/hosts/applied-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-systems-hosts.yml
- group: build
  href: https://artifacts.apis.io/applied-systems/integrations/applied-systems-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/applied-systems-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/applied-systems/vendors/applied-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applied-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www1.appliedsystems.com/en-us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www1.appliedsystems.com/en-us/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www1.appliedsystems.com/en-us/company/newsroom/press-releases/2026/
- group: other
  title: ''
  type: Leadership
  url: https://www1.appliedsystems.com/en-us/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www1.appliedsystems.com/en-us/blog/
- group: auth
  href: https://artifacts.apis.io/applied-systems/security/applied-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appliedsystems.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/applied-systems
- group: docs
  title: ''
  type: Documentation
  url: https://devcenter.myappliedproducts.com/docs/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devcenter.myappliedproducts.com/home
- group: commercial
  href: https://artifacts.apis.io/applied-systems/plans/applied-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/applied-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/applied-systems/rate-limits/applied-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/applied-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/applied-systems/finops/applied-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/applied-systems-finops.yml
coverage:
  checked: '2026-12-07'
  detail: The provider’s documentation is public markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://devcenter.myappliedproducts.com/docs/overview
  - status: 404
    url: https://api.myappliedproducts.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-10'
description: 'Applied Systems is a leading global provider of cloud-based software for the business of insurance, best known for the Applied Epic agency management system (plus TAM, Applied CSR24, and related products). Applied exposes a RESTful developer platform for Applied Epic through the Applied Dev Center at devcenter.myappliedproducts.com, superseding the older Applied Epic SDK. The APIs let certified partners and agencies read and write core Epic data - clients/accounts, policies, contacts, attachments, and activities - over OAuth 2.0. Access is gated: developers register, build and test an app against a sandbox, then submit a production request (name, email, organization, enterprise ID, and Epic database name) that Applied must approve before production credentials are issued. Base URL for the platform is https://api.myappliedproducts.com.'
finops:
- has_sources: true
  method: generated
  name: Applied Systems Finops
  primary_unit: ''
  service_category: Insurance Software and Agency Management
  slug: applied-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/applied-systems.png
layout: provider
modified: '2026-07-10'
name: Applied Systems
nav: Providers
network: true
overview: 'Applied Systems is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Agency Management, Applied Epic, and CRM.


  Applied Systems'' developer surface includes engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Applied Systems Plans Pricing
  plan_count: 3
  slug: applied-systems-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Applied Systems Rate Limits
  slug: applied-systems-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applied-systems/applied-systems-2026-07-25T200753.png
security:
- kind: domain-security
  name: Applied Systems Domain Security
  slug: applied-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: applied-systems
tags:
- Insurance
- Insurtech
- Agency Management
- Applied Epic
- CRM
- Policy Management
website: https://www.appliedsystems.com
---
