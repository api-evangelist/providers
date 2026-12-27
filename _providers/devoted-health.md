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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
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
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 164
  human_in_the_loop: 0
  name: Devoted Health Agentic Access
  operation_count: 300
  slug: devoted-health-agentic-access
  summary_line: 300 operations · 164 acting
api_count: 2
apis:
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The CodeSystem FHIR resource type
  name: Devoted Health CodeSystem API
  slug: devoted-health-codesystem-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The Condition API from Devoted Health — 1 operation(s) for condition.
  name: Devoted Health Condition API
  slug: devoted-health-condition-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The Encounter API from Devoted Health — 1 operation(s) for encounter.
  name: Devoted Health Encounter API
  slug: devoted-health-encounter-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The ExplanationOfBenefit API from Devoted Health — 1 operation(s) for explanationofbenefit.
  name: Devoted Health ExplanationOfBenefit API
  slug: devoted-health-explanationofbenefit-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The List FHIR resource type
  name: Devoted Health List API
  slug: devoted-health-list-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The Location FHIR resource type
  name: Devoted Health Location API
  slug: devoted-health-location-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The Medication API from Devoted Health — 1 operation(s) for medication.
  name: Devoted Health Medication API
  slug: devoted-health-medication-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The MedicationKnowledge FHIR resource type
  name: Devoted Health MedicationKnowledge API
  slug: devoted-health-medicationknowledge-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The OperationDefinition FHIR resource type
  name: Devoted Health OperationDefinition API
  slug: devoted-health-operationdefinition-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The Organization FHIR resource type
  name: Devoted Health Organization API
  slug: devoted-health-organization-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The OrganizationAffiliation FHIR resource type
  name: Devoted Health OrganizationAffiliation API
  slug: devoted-health-organizationaffiliation-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The Patient API from Devoted Health — 2 operation(s) for patient.
  name: Devoted Health Patient API
  slug: devoted-health-patient-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The Practitioner FHIR resource type
  name: Devoted Health Practitioner API
  slug: devoted-health-practitioner-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The StructureDefinition FHIR resource type
  name: Devoted Health StructureDefinition API
  slug: devoted-health-structuredefinition-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The Subscription FHIR resource type
  name: Devoted Health Subscription API
  slug: devoted-health-subscription-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: Server-level operations
  name: Devoted Health System Level Operations API
  slug: devoted-health-system-level-operations-api
- baseURL: https://api.prod.devoted.com/fhir
  baseurl_source: declared
  description: The ValueSet FHIR resource type
  name: Devoted Health ValueSet API
  slug: devoted-health-valueset-api
- description: Public FHIR R4 API for in-network providers, facilities, and pharmacies, based on the Da Vinci PDEX Plan-Net reference implementation.
  name: Provider & Pharmacy Directory API
  slug: provider-pharmacy-directory-api
- description: Public FHIR R4 API for drug formulary information, based on the Da Vinci PDEX US Drug Formulary implementation guide.
  name: Plan Coverage & Formularies API
  slug: plan-coverage-formularies-api
- baseURL: https://fhir.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The HealthcareService FHIR resource type
  name: Devoted Health Healthcare Service API
  slug: devoted-health-healthcare-service-api
- baseURL: https://fhir.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The InsurancePlan FHIR resource type
  name: Devoted Health Insurance Plan API
  slug: devoted-health-insurance-plan-api
- baseURL: https://fhir.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The PractitionerRole FHIR resource type
  name: Devoted Health Practitioner Role API
  slug: devoted-health-practitioner-role-api
- baseURL: https://fhir.devoted.com/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: The SearchParameter FHIR resource type
  name: Devoted Health Search Parameter API
  slug: devoted-health-search-parameter-api
artifact_total: 54
collections:
- collection_type: open
  name: Untitled CodeSystem API
  slug: open-devoted-health-codesystem-api
- collection_type: open
  name: Untitled Condition API
  slug: open-devoted-health-condition-api
- collection_type: open
  name: Untitled Condition Encounter API
  slug: open-devoted-health-encounter-api
- collection_type: open
  name: Untitled Condition ExplanationOfBenefit API
  slug: open-devoted-health-explanationofbenefit-api
- collection_type: open
  name: Untitled CodeSystem HealthcareService API
  slug: open-devoted-health-healthcareservice-api
- collection_type: open
  name: Untitled CodeSystem InsurancePlan API
  slug: open-devoted-health-insuranceplan-api
- collection_type: open
  name: Untitled CodeSystem List API
  slug: open-devoted-health-list-api
- collection_type: open
  name: Untitled CodeSystem Location API
  slug: open-devoted-health-location-api
- collection_type: open
  name: Untitled Condition Medication API
  slug: open-devoted-health-medication-api
- collection_type: open
  name: Untitled CodeSystem MedicationKnowledge API
  slug: open-devoted-health-medicationknowledge-api
- collection_type: open
  name: Untitled CodeSystem OperationDefinition API
  slug: open-devoted-health-operationdefinition-api
- collection_type: open
  name: Untitled CodeSystem Organization API
  slug: open-devoted-health-organization-api
- collection_type: open
  name: Untitled CodeSystem OrganizationAffiliation API
  slug: open-devoted-health-organizationaffiliation-api
- collection_type: open
  name: Untitled Condition Patient API
  slug: open-devoted-health-patient-api
- collection_type: open
  name: Untitled CodeSystem Practitioner API
  slug: open-devoted-health-practitioner-api
- collection_type: open
  name: Untitled CodeSystem PractitionerRole API
  slug: open-devoted-health-practitionerrole-api
- collection_type: open
  name: Untitled CodeSystem SearchParameter API
  slug: open-devoted-health-searchparameter-api
- collection_type: open
  name: Untitled CodeSystem StructureDefinition API
  slug: open-devoted-health-structuredefinition-api
- collection_type: open
  name: Untitled CodeSystem Subscription API
  slug: open-devoted-health-subscription-api
- collection_type: open
  name: Untitled CodeSystem System Level Operations API
  slug: open-devoted-health-system-level-operations-api
- collection_type: open
  name: Untitled CodeSystem ValueSet API
  slug: open-devoted-health-valueset-api
common:
- group: other
  href: https://artifacts.apis.io/devoted-health/capabilities/devoted-health-capability-edges.yml
  title: Devoted Health Business Capability Map
  type: CapabilityMap
  url: capabilities/devoted-health-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://devoted.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.devoted.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.devoted.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://devoted.com/developers/fhir/swagger/
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/UFYvckiAeEjWP49K9
- group: operate
  title: ''
  type: Support
  url: mailto:interop@devoted.com
- group: company
  title: ''
  type: Blog
  url: https://www.devoted.com/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.devoted.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devoted.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/devoted-health/authentication/devoted-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devoted-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devoted-health/scopes/devoted-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devoted-health-scopes.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/well-known/devoted-health-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/devoted-health-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/devoted-health/well-known/devoted-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devoted-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conformance/devoted-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devoted-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/errors/devoted-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/devoted-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/lifecycle/devoted-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devoted-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conventions/devoted-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devoted-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/data-model/devoted-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devoted-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/mcp/devoted-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/devoted-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/llms/devoted-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devoted-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/devoted-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/overlays/devoted-health-patient-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devoted-health-patient-access-overlay.yaml
- group: other
  href: https://artifacts.apis.io/devoted-health/overlays/devoted-health-provider-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devoted-health-provider-directory-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/devoted-health/security/devoted-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devoted-health-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.devoted.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevotedHealth
- group: auth
  href: https://artifacts.apis.io/devoted-health/authentication/devoted-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devoted-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devoted-health/scopes/devoted-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devoted-health-scopes.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/well-known/devoted-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devoted-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conformance/devoted-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devoted-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conventions/devoted-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devoted-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/data-model/devoted-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devoted-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/errors/devoted-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/devoted-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/lifecycle/devoted-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devoted-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/mcp/devoted-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/devoted-health-mcp.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/overlays/devoted-health-patient-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devoted-health-patient-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/devoted-health/llms/devoted-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devoted-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/devoted-health/security/devoted-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devoted-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/agentic-access/devoted-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devoted-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/devoted-health/authentication/devoted-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devoted-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devoted-health/scopes/devoted-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devoted-health-scopes.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/well-known/devoted-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devoted-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conformance/devoted-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devoted-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/conventions/devoted-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devoted-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/data-model/devoted-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devoted-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/errors/devoted-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/devoted-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/devoted-health/lifecycle/devoted-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devoted-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/mcp/devoted-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/devoted-health-mcp.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/overlays/devoted-health-patient-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devoted-health-patient-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/devoted-health/llms/devoted-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devoted-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/devoted-health/security/devoted-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devoted-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/devoted-health/agentic-access/devoted-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devoted-health-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/devoted-health/terms/devoted-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devoted-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/privacy/devoted-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devoted-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devoted-health/eligibility/devoted-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devoted-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/devoted-health/ai-preferences/devoted-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/devoted-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/devoted-health/data-license/devoted-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devoted-health-data-license.yml
created: '2026-07-17'
description: 'Devoted Health is a Medicare Advantage health insurance company that operates its own health plans, clinical care, and pharmacy for older Americans. For developers, Devoted publishes CMS Interoperability (21st Century Cures Act) FHIR R4 (4.0.1) APIs: a member-authorized Patient Access API exposing claims, clinical, and coverage data (Patient, Condition, Encounter, Medication, ExplanationOfBenefit), and public Provider Directory, Pharmacy Directory, and Drug Formulary APIs (Practitioner, Organization, Location, HealthcareService, InsurancePlan, MedicationKnowledge, List). Access uses OAuth 2.0 / OpenID Connect with SMART-on-FHIR authorization; third-party member-facing apps register for a Client ID and Secret through Devoted''s interoperability team.'
image: https://www.devoted.com/wp-content/uploads/2021/03/devoted-health-logo.png
layout: provider
modified: '2026-07-18'
name: Devoted Health
nav: Providers
network: true
overview: 'Devoted Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including CodeSystem API, Condition API, Encounter API, and 20 more. Tagged areas include Company, Healthcare, Health Insurance, Medicare Advantage, and FHIR.


  The Devoted Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Devoted Health''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, getting-started guide, and 51 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Devoted Health API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: devoted-health-rules
scopes:
- name: Devoted Health Scopes
  scope_count: 14
  slug: devoted-health-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.43
      facet: regulatory
      mean: 12.1
      score: 41.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 52.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.8
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 41.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/devoted-health/devoted-health-2026-07-25T211822.png
security:
- kind: authentication
  name: Devoted Health Authentication
  slug: devoted-health-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Devoted Health Domain Security
  slug: devoted-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Look up Devoted Health drug formulary coverage
  slug: devoted-health-drug-formulary-lookup
  url: https://artifacts.apis.io/devoted-health/skills/devoted-health-drug-formulary-lookup.md
- name: Find an in-network Devoted Health provider or location
  slug: devoted-health-find-in-network-provider
  url: https://artifacts.apis.io/devoted-health/skills/devoted-health-find-in-network-provider.md
- name: Retrieve a Devoted Health member's claims and clinical data
  slug: devoted-health-member-patient-access
  url: https://artifacts.apis.io/devoted-health/skills/devoted-health-member-patient-access.md
- name: Retrieve a member's Devoted Health data via the Patient Access API
  slug: devoted-health-patient-access
  url: https://artifacts.apis.io/devoted-health/skills/devoted-health-patient-access.md
- name: Search the Devoted Health provider, pharmacy, and formulary directory
  slug: devoted-health-provider-directory-search
  url: https://artifacts.apis.io/devoted-health/skills/devoted-health-provider-directory-search.md
slug: devoted-health
tags:
- Company
- Healthcare
- Health Insurance
- Medicare Advantage
- FHIR
- Interoperability
- Patient Access
- Provider Directory
- Drug Formulary
- CMS
- HL7
- SMART on FHIR
website: https://devoted.com
---
