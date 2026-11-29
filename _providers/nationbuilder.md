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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 108
  human_in_the_loop: 0
  name: NationBuilder Agentic Access
  operation_count: 190
  slug: nationbuilder-agentic-access
  summary_line: 190 operations · 108 acting
api_count: 1
apis:
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This endpoint is used to get information about deferred or asynchronous processes returned by other endpoints such as adding and removing signups from a list or tagging and untagging signups from a li
  name: NationBuilder Async Processes API
  slug: nationbuilder-async-processes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: AutomationEnrollments link signups to automations. Every AutomationEnrollment belongs to a single Signup and a single Automation. Further information on how signups are enrolled in automations is avai
  name: NationBuilder Automation Enrollments API
  slug: nationbuilder-automation-enrollments-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Automations represent workflows where chains of actions and reactions can be created within a nation. Signups can be enrolled in an automation and are represented via the AutomationEnrollments resourc
  name: NationBuilder Automations API
  slug: nationbuilder-automations-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Ballots are a record of an election and how a person voted for said election. Each ballot is associated with a voter and an election and contains information such as when the ballot was cast, the part
  name: NationBuilder Ballots API
  slug: nationbuilder-ballots-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Broadcasters are the voices who speak publicly on behalf of your nation. All external communications are organized around broadcasters.
  name: NationBuilder Broadcasters API
  slug: nationbuilder-broadcasters-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Contacts are logged interactions between people in your nation. More information about contacts and the fields found in the UI and API interfaces can be found [here](https://support.nationbuilder.com/
  name: NationBuilder Contacts API
  slug: nationbuilder-contacts-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Custom fields are available for Signups and Donations. See [here](https://support.nationbuilder.com/en/articles/2340612-introduction-to-custom-fields) for more information.
  name: NationBuilder Custom Fields API
  slug: nationbuilder-custom-fields-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Tracking codes are used to identify where a financial transaction came from. Users give the tracking code a custom name/slug and use the code to track where a donation was made. Read more about them [
  name: NationBuilder Donation Tracking Codes API
  slug: nationbuilder-donation-tracking-codes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Currently we allow you to record existing donation transactions via API V2. These transactions will not be backed by any kind of financial transaction. See the [docs](https://support.nationbuilder.com
  name: NationBuilder Donations API
  slug: nationbuilder-donations-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Elections are available on nations with voter features enabled. See more information about election functionality [here](https://support.nationbuilder.com/en/articles/2362732-set-up-your-election)
  name: NationBuilder Elections API
  slug: nationbuilder-elections-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This resource is for creating, reading, updating, and deleting Event RSVPs. When creating event RSVPs, the rsvp must be given signup data, either by passing a first name, last name, and email or phone
  name: NationBuilder Event Rsvps API
  slug: nationbuilder-event-rsvps-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This resource is for creating, reading, updating, and deleting ticket levels for events. manage the ticket levels available for the events. Ticket levels and their prices are displayed on public event
  name: NationBuilder Event Ticket Levels API
  slug: nationbuilder-event-ticket-levels-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Resource used for managing event data associated with event pages. More details on events within NationBuilder can be found [here](https://support.nationbuilder.com/en/articles/2319673-setting-up-an-e
  name: NationBuilder Events API
  slug: nationbuilder-events-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: All kinds of data can be imported into a nation, when this happens we create an import resource as a record of the imported data. Each import has a type attribute defining the kind of data being impor
  name: NationBuilder Imports API
  slug: nationbuilder-imports-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Lists are collections of signups. Often created from filters they are useful for grouping signups together by common attributes. They can be used to perform batch updates on signups or as a list of re
  name: NationBuilder Lists API
  slug: nationbuilder-lists-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: 'Referred to as email blasts, mailings send bulk emails to a group of signups at once. Mailings belong to and are sent via a broadcaster. The recipients of a mailing can be selected by lists, filters, '
  name: NationBuilder Mailings API
  slug: nationbuilder-mailings-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Membership types are used to identify memberships assigned to signups. A membership type has many memberships which are assigned a single signup. The only required attribute for the membership type is
  name: NationBuilder Membership Types API
  slug: nationbuilder-membership-types-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: 'A membership is a way to organize supporters and provide additional benefits based on actions they''ve taken or money donated. More information about memberships and the fields found in the UI and API '
  name: NationBuilder Memberships API
  slug: nationbuilder-memberships-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Pages are published on your site. Each page type offers different features, you can view them [here](https://support.nationbuilder.com/en/articles/2319593-types-of-nationbuilder-pages).
  name: NationBuilder Pages API
  slug: nationbuilder-pages-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Documents a signup's step along a path journey.
  name: NationBuilder Path Histories API
  slug: nationbuilder-path-histories-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Documents the status change of a path journey.
  name: NationBuilder Path Journey Status Changes API
  slug: nationbuilder-path-journey-status-changes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Path journeys are the relationship between signups and paths. Further information available [here](https://support.nationbuilder.com/en/articles/3055899-create-paths#create-a-path).
  name: NationBuilder Path Journeys API
  slug: nationbuilder-path-journeys-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Path steps name the positions within a path a signup can be assigned to. Further information available [here](https://support.nationbuilder.com/en/articles/3055899-create-paths#add-steps-to-the-path)
  name: NationBuilder Path Steps API
  slug: nationbuilder-path-steps-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Paths store information about path journeys and steps. They are related to signups via path journeys. A path can be assigned many path journeys and path steps. Further information available [here](htt
  name: NationBuilder Paths API
  slug: nationbuilder-paths-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Petition signatures are the relationship between petitions and signups.
  name: NationBuilder Petition Signatures API
  slug: nationbuilder-petition-signatures-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Petitions are pages on your site that can be signed and shared by your supporters. Learn more about them [here](https://support.nationbuilder.com/en/articles/2327303-create-a-petition).
  name: NationBuilder Petitions API
  slug: nationbuilder-petitions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Pledges are a promise from a signup to donate to your cause. These are not donations. Further information available [here](https://support.nationbuilder.com/en/articles/2344197-fundraising-with-nation
  name: NationBuilder Pledges API
  slug: nationbuilder-pledges-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Precincts are districts used by political campaigns. Read more about them [here](https://support.nationbuilder.com/en/articles/2471652-creating-and-viewing-political-precincts).
  name: NationBuilder Precincts API
  slug: nationbuilder-precincts-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Valid relationship types are ["affiliate-affiliate", "alum-school", "assistant-assisted", "board_member-organization", "candidate-committee", "chapter-parent", "child-parent", "consultant-organization
  name: NationBuilder Relationships API
  slug: nationbuilder-relationships-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Profile information for a signup that can be displayed on a public site page. Read more on public profiles [here](https://support.nationbuilder.com/en/articles/2327657-how-public-profile-pages-work).
  name: NationBuilder Signup Profiles API
  slug: nationbuilder-signup-profiles-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Signup taggings are the relation between a signup and a tag.
  name: NationBuilder Signup Taggings API
  slug: nationbuilder-signup-taggings-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Tags are used to quickly identify signups by certain characteristics. They are related to signups through SignupTaggings. Read more about them [here](https://support.nationbuilder.com/en/articles/2305
  name: NationBuilder Signup Tags API
  slug: nationbuilder-signup-tags-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Signups store information about people in your nation. Further information available [here](https://support.nationbuilder.com/en/articles/8810042-how-records-are-added-to-the-people-database).
  name: NationBuilder Signups API
  slug: nationbuilder-signups-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: A site is how supporters interact with your nation. Each site has a theme and many pages that can be drafted and published later to be viewed publicly. Read more about sites [here](https://support.nat
  name: NationBuilder Sites API
  slug: nationbuilder-sites-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Suggestion boxes are containers for collecting suggestions from your community. They live on website pages, and define the settings, auto-responses, categorization tags, and moderation rules for sugge
  name: NationBuilder Suggestion Boxes API
  slug: nationbuilder-suggestion-boxes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Suggestions are individual ideas or proposals submitted to suggestion boxes on your site. They can be responded to, categorized, and managed by administrators. **Responding to Suggestions:** Responses
  name: NationBuilder Suggestions API
  slug: nationbuilder-suggestions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: The potential answers to a survey question.
  name: NationBuilder Survey Question Possible Responses API
  slug: nationbuilder-survey-question-possible-responses-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: User responses to Survey Questions.
  name: NationBuilder Survey Question Responses API
  slug: nationbuilder-survey-question-responses-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Questions asked within a survey.
  name: NationBuilder Survey Questions API
  slug: nationbuilder-survey-questions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Surveys have questions with possible responses. These questions also have responses from the users.
  name: NationBuilder Surveys API
  slug: nationbuilder-surveys-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Voter records store the ballot history of a single signup.
  name: NationBuilder Voters API
  slug: nationbuilder-voters-api
artifact_total: 94
collections:
- collection_type: open
  name: NationBuilder V2 Async Processes API
  slug: open-nationbuilder-async-processes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Automation Enrollments API
  slug: open-nationbuilder-automation-enrollments-api
- collection_type: open
  name: NationBuilder V2 Async Processes Automations API
  slug: open-nationbuilder-automations-api
- collection_type: open
  name: NationBuilder V2 Async Processes Ballots API
  slug: open-nationbuilder-ballots-api
- collection_type: open
  name: NationBuilder V2 Async Processes Broadcasters API
  slug: open-nationbuilder-broadcasters-api
- collection_type: open
  name: NationBuilder V2 Async Processes Contacts API
  slug: open-nationbuilder-contacts-api
- collection_type: open
  name: NationBuilder V2 Async Processes Custom Fields API
  slug: open-nationbuilder-custom-fields-api
- collection_type: open
  name: NationBuilder V2 Async Processes Donation Tracking Codes API
  slug: open-nationbuilder-donation-tracking-codes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Donations API
  slug: open-nationbuilder-donations-api
- collection_type: open
  name: NationBuilder V2 Async Processes Elections API
  slug: open-nationbuilder-elections-api
- collection_type: open
  name: NationBuilder V2 Async Processes Event Rsvps API
  slug: open-nationbuilder-event-rsvps-api
- collection_type: open
  name: NationBuilder V2 Async Processes Event Ticket Levels API
  slug: open-nationbuilder-event-ticket-levels-api
- collection_type: open
  name: NationBuilder V2 Async Processes Events API
  slug: open-nationbuilder-events-api
- collection_type: open
  name: NationBuilder V2 Async Processes Imports API
  slug: open-nationbuilder-imports-api
- collection_type: open
  name: NationBuilder V2 Async Processes Lists API
  slug: open-nationbuilder-lists-api
- collection_type: open
  name: NationBuilder V2 Async Processes Mailings API
  slug: open-nationbuilder-mailings-api
- collection_type: open
  name: NationBuilder V2 Async Processes Membership Types API
  slug: open-nationbuilder-membership-types-api
- collection_type: open
  name: NationBuilder V2 Async Processes Memberships API
  slug: open-nationbuilder-memberships-api
- collection_type: open
  name: NationBuilder V2 Async Processes Pages API
  slug: open-nationbuilder-pages-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Histories API
  slug: open-nationbuilder-path-histories-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Journey Status Changes API
  slug: open-nationbuilder-path-journey-status-changes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Journeys API
  slug: open-nationbuilder-path-journeys-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Steps API
  slug: open-nationbuilder-path-steps-api
- collection_type: open
  name: NationBuilder V2 Async Processes Paths API
  slug: open-nationbuilder-paths-api
- collection_type: open
  name: NationBuilder V2 Async Processes Petition Signatures API
  slug: open-nationbuilder-petition-signatures-api
- collection_type: open
  name: NationBuilder V2 Async Processes Petitions API
  slug: open-nationbuilder-petitions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Pledges API
  slug: open-nationbuilder-pledges-api
- collection_type: open
  name: NationBuilder V2 Async Processes Precincts API
  slug: open-nationbuilder-precincts-api
- collection_type: open
  name: NationBuilder V2 Async Processes Relationships API
  slug: open-nationbuilder-relationships-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Profiles API
  slug: open-nationbuilder-signup-profiles-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Taggings API
  slug: open-nationbuilder-signup-taggings-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Tags API
  slug: open-nationbuilder-signup-tags-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signups API
  slug: open-nationbuilder-signups-api
- collection_type: open
  name: NationBuilder V2 Async Processes Sites API
  slug: open-nationbuilder-sites-api
- collection_type: open
  name: NationBuilder V2 Async Processes Suggestion Boxes API
  slug: open-nationbuilder-suggestion-boxes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Suggestions API
  slug: open-nationbuilder-suggestions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Question Possible Responses API
  slug: open-nationbuilder-survey-question-possible-responses-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Question Responses API
  slug: open-nationbuilder-survey-question-responses-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Questions API
  slug: open-nationbuilder-survey-questions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Surveys API
  slug: open-nationbuilder-surveys-api
- collection_type: open
  name: NationBuilder V2 Async Processes Voters API
  slug: open-nationbuilder-voters-api
common:
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/plans/nationbuilder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nationbuilder-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/capabilities/nationbuilder-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nationbuilder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/agentic-access/nationbuilder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nationbuilder-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://nationbuilder.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.nationbuilder.com/en/collections/10408291-api
- group: docs
  title: ''
  type: Documentation
  url: https://support.nationbuilder.com/en/collections/10408291-api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.nationbuilder.com/en/articles/9869274-nationbuilder-api-quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://support.nationbuilder.com/
- group: company
  title: ''
  type: Blog
  url: https://nationbuilder.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nationbuilder.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nationbuilder.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nationbuilder.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nationbuilder.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nationbuilder
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nationbuilder.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.nationbuilder.com/en/articles/2869824-where-can-i-find-out-what-s-new-or-been-updated-fixed-in-nationbuilder
- group: operate
  href: https://artifacts.apis.io/nationbuilder/changelog/nationbuilder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nationbuilder-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/mcp/nationbuilder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nationbuilder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/overlays/nationbuilder-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nationbuilder-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nationbuilder/authentication/nationbuilder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nationbuilder-authentication.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/conventions/nationbuilder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nationbuilder-conventions.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/lifecycle/nationbuilder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nationbuilder-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nationbuilder/lifecycle/nationbuilder-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nationbuilder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/errors/nationbuilder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nationbuilder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/conformance/nationbuilder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nationbuilder-conformance.yml
- group: build
  href: https://artifacts.apis.io/nationbuilder/packages/nationbuilder-packages.yml
  title: ''
  type: Packages
  url: packages/nationbuilder-packages.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/data-model/nationbuilder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nationbuilder-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nationbuilder/rate-limits/nationbuilder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nationbuilder-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/llms/nationbuilder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nationbuilder-llms.txt
- group: auth
  href: https://artifacts.apis.io/nationbuilder/security/nationbuilder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nationbuilder-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/terms/nationbuilder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nationbuilder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/privacy/nationbuilder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nationbuilder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/eligibility/nationbuilder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nationbuilder-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/data-license/nationbuilder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nationbuilder-data-license.yml
created: '2026-07-17'
description: 'NationBuilder is a community-engagement and organizing platform for political campaigns, advocacy groups, nonprofits, and membership organizations, pairing a supporter CRM with a website/page builder, email and text messaging, event and petition tools, and integrated fundraising. Its developer surface is a REST API offered in two flavors: the current v2 API, which follows the JSON:API specification and authenticates with OAuth 2.0 (authorization-code with optional PKCE and refresh tokens), and a legacy v1 API that uses per-nation API tokens. The API exposes people/signups, donations, events, petitions, memberships, lists, tags, and related resources so integrators can sync supporter data and automate outreach. NationBuilder is multi-tenant: each nation is reached at its own {nation-slug}.nationbuilder.com host.'
finops:
- has_sources: true
  method: derived
  name: NationBuilder Finops
  primary_unit: add-on
  service_category: ''
  slug: nationbuilder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nationbuilder.png
layout: provider
modified: '2026-07-20'
name: NationBuilder
nav: Providers
network: true
overview: 'NationBuilder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Async Processes API, Automation Enrollments API, Automations API, and 38 more. Tagged areas include Community Organizing, CRM, Political, Non-Profit, and Fundraising.


  The NationBuilder catalog on APIs.io includes 1 Spectral governance ruleset.


  NationBuilder''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 28 more developer resources.'
plans:
- name: NationBuilder Plans Pricing
  plan_count: 10
  slug: nationbuilder-plans-pricing
- name: NationBuilder Price Estimates
  plan_count: 0
  slug: nationbuilder-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: NationBuilder Rate Limits
  slug: nationbuilder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NationBuilder API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: nationbuilder-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 62.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.36
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/nationbuilder/nationbuilder-2026-08-17T124218.png
security:
- kind: authentication
  name: NationBuilder Authentication
  slug: nationbuilder-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: NationBuilder Domain Security
  slug: nationbuilder-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Create an event and manage RSVPs
  slug: nationbuilder-manage-event
- name: Record a donation for a supporter
  slug: nationbuilder-record-donation
- name: Run a petition and collect signatures
  slug: nationbuilder-run-petition
- name: Sync a supporter into a NationBuilder nation
  slug: nationbuilder-sync-supporter
slug: nationbuilder
tags:
- Community Organizing
- CRM
- Political
- Non-Profit
- Fundraising
- Advocacy
- Website Builder
- Event
- Email
- JSON:API
website: https://nationbuilder.com
---
